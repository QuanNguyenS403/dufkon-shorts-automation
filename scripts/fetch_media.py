"""Fetch free vertical B-roll (NASA & Wikimedia zero-key + Pexels & Pixabay free-key) for missing scenes."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import time
import urllib.parse
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import requests
from dotenv import load_dotenv
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

REPO_ROOT = Path(__file__).resolve().parent.parent
import subprocess
if hasattr(subprocess, "CREATE_NO_WINDOW") and not getattr(subprocess.run, "_no_window", False):
    _orig_subprocess_run = subprocess.run

    def _run_no_window(*args, **kwargs):
        kwargs.setdefault("creationflags", subprocess.CREATE_NO_WINDOW)
        return _orig_subprocess_run(*args, **kwargs)

    _run_no_window._no_window = True
    subprocess.run = _run_no_window

HTTP_HEADERS = {"User-Agent": "YoutubeShortsAutomation/1.0 (https://dufkon.com; contact@dufkon.com)"}
IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp"}
VIDEO_EXTS = {".mp4", ".mov", ".mkv", ".webm"}

_SESSION: requests.Session | None = None


def _get_http_session() -> requests.Session:
    """Return a shared requests.Session configured with urllib3 Retry for transient TLS/HTTP errors."""
    global _SESSION
    if _SESSION is None:
        session = requests.Session()
        retry_cfg = Retry(
            total=4,
            connect=4,
            read=4,
            status=4,
            backoff_factor=2,
            status_forcelist=(429, 500, 502, 503, 504),
            allowed_methods=frozenset({"GET", "HEAD"}),
            raise_on_status=False,
        )
        adapter = HTTPAdapter(max_retries=retry_cfg, pool_connections=8, pool_maxsize=8)
        session.mount("https://", adapter)
        session.mount("http://", adapter)
        _SESSION = session
    return _SESSION


def _reset_http_session() -> None:
    """Close and clear the shared session after TLS/EOF errors so next attempt opens a fresh connection."""
    global _SESSION
    if _SESSION is not None:
        try:
            _SESSION.close()
        except Exception:
            pass
        _SESSION = None


def _request_with_retry(
    method: str,
    url: str,
    *,
    max_attempts: int = 4,
    backoff_base: float = 2.0,
    **kwargs: Any,
) -> requests.Response | None:
    """Execute an HTTP request with exponential backoff on SSL/EOF/connection/timeout errors."""
    kwargs.setdefault("headers", HTTP_HEADERS)
    kwargs.setdefault("timeout", 20)
    last_exc: Exception | None = None
    for attempt in range(1, max_attempts + 1):
        session = _get_http_session()
        try:
            resp = session.request(method, url, **kwargs)
            return resp
        except requests.exceptions.RequestException as exc:
            last_exc = exc
            if isinstance(exc, requests.exceptions.SSLError):
                _reset_http_session()
            if attempt < max_attempts:
                sleep_s = backoff_base * (2 ** (attempt - 1))
                print(f"[HTTP Retry {attempt}/{max_attempts}] {url[:80]} -> {exc}; sleeping {sleep_s:.1f}s")
                time.sleep(sleep_s)
    print(f"[HTTP Warn] Request failed after {max_attempts} attempts ({url[:80]}): {last_exc}")
    return None


def _is_valid_media(file_path: Path) -> bool:
    if not file_path.exists() or file_path.stat().st_size < 1024:
        return False
    if file_path.suffix.lower() in VIDEO_EXTS:
        try:
            cmd = [
                "ffprobe",
                "-v",
                "error",
                "-show_entries",
                "format=duration",
                "-of",
                "default=noprint_wrappers=1:nokey=1",
                str(file_path),
            ]
            res = subprocess.run(cmd, capture_output=True, text=True, timeout=5)
            return res.returncode == 0 and float(res.stdout.strip()) > 0
        except Exception:
            return False
    return True


def _existing_media(job_dir: Path, clip_rel: str) -> Path | None:
    candidate = job_dir / clip_rel
    if _is_valid_media(candidate):
        return candidate
    stem = candidate.with_suffix("")
    for ext in (*VIDEO_EXTS, *IMAGE_EXTS):
        alt = stem.with_suffix(ext)
        if _is_valid_media(alt):
            return alt
    return None


def _download_file(url: str, dst_path: Path, headers: dict[str, str] | None = None, max_attempts: int = 3) -> Path:
    dst_path.parent.mkdir(parents=True, exist_ok=True)
    safe_url = urllib.parse.quote(url, safe=":/%?=&")
    tmp_path = dst_path.with_suffix(dst_path.suffix + ".part")
    last_exc: Exception | None = None

    for attempt in range(1, max_attempts + 1):
        session = _get_http_session()
        try:
            with session.get(safe_url, headers=headers or HTTP_HEADERS, stream=True, timeout=(15, 60)) as resp:
                resp.raise_for_status()
                with tmp_path.open("wb") as f:
                    for chunk in resp.iter_content(chunk_size=262144):
                        if chunk:
                            f.write(chunk)
            if not _is_valid_media(tmp_path):
                raise ValueError(f"Downloaded media failed validation: {tmp_path}")
            tmp_path.replace(dst_path)
            return dst_path
        except (requests.exceptions.RequestException, OSError, ValueError) as exc:
            last_exc = exc
            tmp_path.unlink(missing_ok=True)
            if isinstance(exc, requests.exceptions.SSLError):
                _reset_http_session()
            if attempt < max_attempts:
                sleep_s = 1.5 * (2 ** (attempt - 1))
                print(f"[Download Retry {attempt}/{max_attempts}] {safe_url[:80]} -> {exc}; sleeping {sleep_s:.1f}s")
                time.sleep(sleep_s)

    raise RuntimeError(f"Failed to download {safe_url} after {max_attempts} attempts: {last_exc}") from last_exc


def search_pexels(query: str, api_key: str) -> tuple[str, str] | None:
    """Return (media_url, ext) from Pexels portrait video or photo search."""
    headers = {"Authorization": api_key, **HTTP_HEADERS}
    v_resp = _request_with_retry(
        "GET",
        "https://api.pexels.com/videos/search",
        headers=headers,
        params={"query": query, "orientation": "portrait", "per_page": 5},
        timeout=(10, 15),
    )
    if v_resp is not None and v_resp.ok:
        for video in v_resp.json().get("videos", []):
            files = sorted(
                video.get("video_files", []),
                key=lambda x: abs(int(x.get("height", 0)) - 1920),
            )
            for vf in files:
                if vf.get("file_type") == "video/mp4" and vf.get("link"):
                    return str(vf["link"]), ".mp4"
    p_resp = _request_with_retry(
        "GET",
        "https://api.pexels.com/v1/search",
        headers=headers,
        params={"query": query, "orientation": "portrait", "per_page": 3},
        timeout=(10, 15),
    )
    if p_resp is not None and p_resp.ok:
        for photo in p_resp.json().get("photos", []):
            src = photo.get("src", {}).get("large2x") or photo.get("src", {}).get("original")
            if src:
                return str(src), ".jpg"
    return None


def search_pixabay(query: str, api_key: str) -> tuple[str, str] | None:
    """Return (media_url, ext) from Pixabay free video or photo search."""
    v_resp = _request_with_retry(
        "GET",
        "https://pixabay.com/api/videos/",
        headers=HTTP_HEADERS,
        params={"key": api_key, "q": query, "per_page": 5},
        timeout=(10, 15),
    )
    if v_resp is not None and v_resp.ok:
        for hit in v_resp.json().get("hits", []):
            videos = hit.get("videos", {})
            for tier in ("medium", "large", "small"):
                url = videos.get(tier, {}).get("url")
                if url:
                    return str(url), ".mp4"
    p_resp = _request_with_retry(
        "GET",
        "https://pixabay.com/api/",
        headers=HTTP_HEADERS,
        params={"key": api_key, "q": query, "image_type": "photo", "orientation": "vertical", "per_page": 5},
        timeout=(10, 15),
    )
    if p_resp is not None and p_resp.ok:
        for hit in p_resp.json().get("hits", []):
            url = hit.get("largeImageURL")
            if url:
                return str(url), ".jpg"
    return None


def search_nasa(query: str) -> tuple[str, str] | None:
    """Return (media_url, ext) from NASA Image and Video Library (zero API key)."""
    for media_type in ("video", "image"):
        resp = _request_with_retry(
            "GET",
            "https://images-api.nasa.gov/search",
            headers=HTTP_HEADERS,
            params={"q": query, "media_type": media_type, "page_size": 5},
            timeout=(10, 20),
        )
        if resp is None or not resp.ok:
            continue
        try:
            items = resp.json().get("collection", {}).get("items", [])
        except Exception:
            continue
        for item in items:
            meta = (item.get("data") or [{}])[0]
            rights_text = f"{meta.get('description', '')} {meta.get('secondary_creator', '')}".lower()
            if any(
                flag in rights_text
                for flag in ("copyright", "all rights reserved", "getty", "reuters", "ap photo", "third party")
            ):
                continue
            href = item.get("href")
            if not href:
                continue
            manifest = _request_with_retry("GET", href, headers=HTTP_HEADERS, timeout=(10, 20))
            if manifest is None or not manifest.ok:
                continue
            try:
                urls = manifest.json()
            except Exception:
                continue
            if media_type == "video":
                mp4 = (
                    next((u for u in urls if isinstance(u, str) and "~small.mp4" in u.lower()), None)
                    or next((u for u in urls if isinstance(u, str) and "~mobile.mp4" in u.lower()), None)
                    or next((u for u in urls if isinstance(u, str) and "~medium.mp4" in u.lower()), None)
                    or next((u for u in urls if isinstance(u, str) and "~large.mp4" in u.lower()), None)
                    or next((u for u in urls if isinstance(u, str) and u.lower().endswith(".mp4")), None)
                )
                if mp4:
                    try:
                        safe_u = urllib.parse.quote(mp4, safe=":/%?=&")
                        h = _request_with_retry("HEAD", safe_u, headers=HTTP_HEADERS, allow_redirects=True, timeout=8, max_attempts=2)
                        cl = int(h.headers.get("content-length", 0)) if h is not None else 0
                        if cl > 65_000_000:
                            continue
                    except Exception:
                        pass
                    return mp4, ".mp4"
            else:
                img = next(
                    (u for u in urls if isinstance(u, str) and "~orig" in u and u.lower().endswith((".jpg", ".png"))),
                    None,
                ) or next((u for u in urls if isinstance(u, str) and u.lower().endswith((".jpg", ".png"))), None)
                if img:
                    ext = ".png" if img.lower().endswith(".png") else ".jpg"
                    return img, ext
    return None


def search_wikimedia(query: str) -> tuple[str, str] | None:
    """Return (media_url, ext) from Wikimedia Commons API (zero API key)."""
    resp = _request_with_retry(
        "GET",
        "https://commons.wikimedia.org/w/api.php",
        headers=HTTP_HEADERS,
        params={
            "action": "query",
            "generator": "search",
            "gsrnamespace": 6,
            "gsrsearch": query,
            "gsrlimit": 8,
            "prop": "imageinfo",
            "iiprop": "url|mime|size",
            "format": "json",
        },
        timeout=(10, 20),
    )
    if resp is None or not resp.ok:
        return None
    try:
        pages = resp.json().get("query", {}).get("pages", {})
    except Exception:
        return None
    for page in pages.values():
        infos = page.get("imageinfo") or []
        if not infos:
            continue
        info = infos[0]
        mime = str(info.get("mime", ""))
        url = str(info.get("url", ""))
        if mime in ("image/jpeg", "image/png") and url:
            return url, ".png" if mime == "image/png" else ".jpg"
    return None


def derive_query(scene: dict[str, Any]) -> str:
    """Choose explicit stock_query or derive concise keywords from narration."""
    if scene.get("stock_query"):
        return str(scene["stock_query"]).strip()
    words = [w.strip(".,!?;:\"'—") for w in str(scene.get("narration", "")).split()]
    keywords = [w for w in words if len(w) > 3][:4]
    return " ".join(keywords) or "outer space astronaut"


def fetch_missing_media(
    job_path: Path,
    source: str = "auto",
    overwrite: bool = False,
) -> list[Path]:
    """Fetch free media into missing clips/scene_XX.* targets for a job."""
    load_dotenv(REPO_ROOT / ".env")
    pexels_key = os.getenv("PEXELS_API_KEY", "").strip()
    pixabay_key = os.getenv("PIXABAY_API_KEY", "").strip()

    job_dir = job_path.parent
    job = json.loads(job_path.read_text(encoding="utf-8"))
    downloaded: list[Path] = []

    for scene in job.get("scenes", []):
        rel = str(scene["clip_file"])
        existing = _existing_media(job_dir, rel)
        if existing and not overwrite:
            print(f"[Scene {scene['index']}] Keep existing: {existing}")
            continue

        query = derive_query(scene)
        result: tuple[str, str] | None = None
        used_source = ""
        matched_query = query

        job_niche = str(job.get("niche", "")).lower()
        is_ancient = any(k in job_niche for k in ("ancient", "history", "myth"))
        job_topic = str(job.get("title", "")).lower()
        planetary_terms = (
            "moon",
            "apollo",
            "mars",
            "perseverance",
            "curiosity",
            "rover",
            "venus",
            "titan",
            "cassini",
            "jupiter",
            "saturn",
            "neptune",
            "europa",
            "io",
            "nasa",
            "spacecraft",
            "probe",
            "astronaut",
            "crater",
        )
        is_space_lab_or_planetary = (
            "space_lab" in job_niche
            or "spacelab" in job_niche
            or any(term in query.lower() or term in job_topic for term in planetary_terms)
        )

        if source != "auto":
            order = [source]
        elif is_ancient:
            # For Ancient History & Mythology, prioritize Wikimedia Commons (museum busts, coins, artifacts)
            # and portrait historical stock from Pexels/Pixabay; never query NASA space archives.
            order = ["wikimedia", "pexels", "pixabay"]
        elif is_space_lab_or_planetary:
            # For Dufkon Space Lab & planetary tests, prioritize authentic NASA & Wikimedia mission archives first.
            order = ["nasa", "wikimedia", "pexels", "pixabay"]
        else:
            order = ["pexels", "pixabay", "nasa", "wikimedia"]

        # Domain-aware query relaxation (never fall back to deep space for non-space topics)
        query_candidates = [query]
        words = [w.strip() for w in query.split() if len(w.strip()) > 2]
        if len(words) > 2:
            query_candidates.append(" ".join(words[:2]))
        if job_topic:
            stop_words = ("what", "happens", "when", "your", "does", "with", "really", "looked", "like", "actually")
            topic_words = [w.strip(".,?!:;()\"'") for w in job_topic.split() if len(w) > 3 and w not in stop_words][:3]
            if topic_words:
                query_candidates.append(" ".join(topic_words))
        if is_ancient:
            query_candidates.extend(["ancient marble statue", "ancient temple ruins", "archaeology museum artifact"])
        else:
            space_keywords = ("black hole", "star", "planet", "sun", "moon", "galaxy", "magnetar", "gamma", "cosmos", "space")
            if any(k in job_topic or k in query.lower() for k in space_keywords):
                query_candidates.extend(["deep space nebula", "astronomy cosmos"])

        downloaded_dst: Path | None = None
        downloaded_url = ""
        for candidate_q in query_candidates:
            for src in order:
                if src == "pexels" and pexels_key:
                    result = search_pexels(candidate_q, pexels_key)
                elif src == "pixabay" and pixabay_key:
                    result = search_pixabay(candidate_q, pixabay_key)
                elif src == "nasa":
                    result = search_nasa(candidate_q)
                elif src == "wikimedia":
                    result = search_wikimedia(candidate_q)
                else:
                    result = None
                if result:
                    url, ext = result
                    dst_candidate = (job_dir / rel).with_suffix(ext)
                    try:
                        _download_file(url, dst_candidate)
                        used_source = src
                        matched_query = candidate_q
                        downloaded_dst = dst_candidate
                        downloaded_url = url
                        break
                    except Exception as exc:
                        print(f"[Scene {scene['index']}] Download failed from {src} ({url[:70]}): {exc}; trying fallback...")
                        result = None
            if downloaded_dst is not None:
                break

        if downloaded_dst is None:
            print(f"[Scene {scene['index']}] No free match for queries: {query_candidates[:2]}")
            continue

        url = downloaded_url
        dst = downloaded_dst
        sha256 = hashlib.sha256(dst.read_bytes()).hexdigest()
        license_map = {
            "pexels": "Pexels License (Free Commercial)",
            "pixabay": "Pixabay Content License (Free Commercial)",
            "nasa": "NASA Public Domain (No Copyright)",
            "wikimedia": "Wikimedia Commons (Check Attribution)",
        }
        manifest_path = job_dir / "media_manifest.json"
        manifest = (
            json.loads(manifest_path.read_text(encoding="utf-8"))
            if manifest_path.exists()
            else {"job_id": job_dir.name, "assets": []}
        )
        manifest["assets"] = [a for a in manifest.get("assets", []) if a.get("scene_index") != scene["index"]]
        manifest["assets"].append(
            {
                "scene_index": scene["index"],
                "source_provider": used_source,
                "source_url": url,
                "matched_query": matched_query,
                "license_name": license_map.get(used_source, "Unknown"),
                "commercial_allowed": True,
                "checksum_sha256": sha256,
                "local_path": str(dst.relative_to(job_dir)),
                "fetched_at": datetime.now(timezone.utc).isoformat(),
            }
        )
        manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"[Scene {scene['index']}] Downloaded from {used_source} (q='{matched_query}') -> {dst}")
        downloaded.append(dst)

    return downloaded


def main() -> None:
    parser = argparse.ArgumentParser(description="Fetch free stock/public-domain media for missing Short scenes.")
    parser.add_argument("--job", type=Path, required=True, help="Path to job.json")
    parser.add_argument(
        "--source",
        choices=["auto", "pexels", "pixabay", "nasa", "wikimedia"],
        default="auto",
        help="Preferred free media source",
    )
    parser.add_argument("--overwrite", action="store_true", help="Overwrite existing scene clips")
    args = parser.parse_args()

    fetch_missing_media(args.job.resolve(), source=args.source, overwrite=args.overwrite)


if __name__ == "__main__":
    main()
