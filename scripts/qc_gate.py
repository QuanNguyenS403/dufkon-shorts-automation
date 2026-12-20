"""Independent 100-point Critic QC Gate for Dufkon YouTube Shorts."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from db import compute_file_sha256, compute_script_hash, record_qc_result  # noqa: E402
from prep_video import probe_video  # noqa: E402

REPO_ROOT = SCRIPTS_DIR.parent

DEFAULT_BANNED_PHRASES = [
    "in less than three seconds, the cascading pressure and thermal shift",
    "the scientific physics behind this are far more devastating",
    "fundamental molecular equilibrium breaks down",
    "could human technology ever prevent an event like this",
    "in today's video",
    "have you ever wondered",
    "buckle up",
    "let's dive in",
    "without further ado",
    "in this modern world",
    "mind-blowing journey",
    "perfect solution",
]


def _load_banned_phrases() -> list[str]:
    phrases = list(DEFAULT_BANNED_PHRASES)
    for rel in (
        "agent_brain/1_knowledge/persona_profile.yaml",
        "agent_brain/4_learned_rules/do_not_repeat.yaml",
    ):
        p = REPO_ROOT / rel
        if not p.exists():
            continue
        try:
            import yaml  # type: ignore

            data = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
            for key in ("banned_phrases", "blocked_fallback_signatures"):
                for item in data.get(key, []) or []:
                    s = str(item).strip().lower()
                    if s and s not in phrases:
                        phrases.append(s)
        except Exception:
            for line in p.read_text(encoding="utf-8").splitlines():
                stripped = line.strip()
                if stripped.startswith("- "):
                    val = stripped[2:].strip().strip('"').strip("'").lower()
                    if val and val not in phrases and " " in val:
                        phrases.append(val)
    return phrases


def _topic_alignment_ok(job_id: str, job: dict[str, Any]) -> tuple[bool, str]:
    """Catch severe topic/script mismatches (e.g. batch_15 sun-becomes-black-hole)."""
    title = str(job.get("title", "")).lower()
    narr = " ".join(str(s.get("narration", "")) for s in job.get("scenes", [])).lower()

    if "sun_becomes_black_hole" in job_id and "fall into a black hole" in title:
        return False, "Topic/script mismatch: job_id is sun_becomes_black_hole but title/script is 'Fall Into a Black Hole'."
    if "sun" in job_id and "sun" not in title and "sun" not in narr:
        return False, f"Topic/script mismatch: '{job_id}' does not mention 'sun' in title or narration."
    return True, ""


_SEMANTIC_STOPWORDS = {
    "what",
    "happens",
    "happened",
    "if",
    "would",
    "could",
    "did",
    "does",
    "actually",
    "really",
    "right",
    "now",
    "today",
    "tonight",
    "just",
    "single",
    "your",
    "our",
    "you",
    "the",
    "for",
    "and",
    "with",
    "from",
    "into",
    "inside",
    "onto",
    "about",
    "this",
    "that",
    "why",
    "how",
    "when",
    "where",
    "which",
    "shorts",
    "shor",
    "earth",
    "world",
}

_SATURATED_CLUSTERS = (
    ({"needle", "light", "speed"}, "needle_at_light_speed"),
    ({"mariana", "trench", "drain"}, "mariana_trench_drain"),
    ({"ring", "saturn"}, "earth_rings_like_saturn"),
    ({"gamma", "ray", "burst"}, "gamma_ray_burst_earth"),
    ({"wall", "sound", "see"}, "see_through_walls_sound"),
)

_OFFICE_BROLL_PHRASES = (
    "office desk",
    "business meeting",
    "people behind desk",
    "people at desk",
    "corporate office",
    "podcast studio",
)


def validate_title_integrity(title: str) -> list[str]:
    """Ensure title is a complete, non-truncated question with no hashtags or unclosed brackets."""
    issues: list[str] = []
    clean = str(title or "").strip()
    if not clean:
        return ["Title is missing."]
    if len(clean) > 70:
        issues.append(f"Title too long ({len(clean)} > 70 chars).")
    if "#" in clean:
        issues.append("Hashtags (#Shorts / #Shor) are banned from title; put #Shorts in description only.")
    if clean.count("(") != clean.count(")") or clean.count("[") != clean.count("]"):
        issues.append("Title contains unclosed/truncated parentheses or brackets.")
    dangling_endings = ("&", "-", ":", ",", "or", "and", "the", "of", "at", "in", "to", "a", "an")
    last_word = clean.split()[-1].lower() if clean.split() else ""
    if clean.endswith(("(", "[", "&", "-", ":", ",")) or last_word in dangling_endings:
        issues.append(f"Title appears truncated mid-thought ('{clean[-18:]}').")
    return issues


def validate_science_and_visual_precision(job: dict[str, Any]) -> list[str]:
    """Catch known scientific misstatements and irrelevant office/desk B-roll queries."""
    issues: list[str] = []
    title = str(job.get("title", ""))
    scenes = job.get("scenes", [])
    full_narr = " ".join(str(s.get("narration", "")) for s in scenes)
    combined_lower = f"{title} {full_narr}".lower()

    if "rained gasoline" in combined_lower or "gasoline on titan" in combined_lower:
        issues.append("Scientific imprecision: Titan has liquid methane/ethane rain, not commercial 'gasoline'.")

    title_lower = title.lower()
    for text_label, text_val in (("title", title_lower), ("narration", full_narr.lower())):
        if "at light speed" in text_val or "speed of light" in text_val:
            mass_projectiles = ("needle", "sand", "grain", "bullet", "baseball", "rock", "marble")
            if any(p in text_val for p in mass_projectiles):
                if not any(q in text_val for q in ("%", "99", "near", "almost", "close to", "fraction of", "below")):
                    issues.append(
                        f"Scientific imprecision in {text_label}: rest-mass projectile cannot travel at 100% light speed; qualify with '< 100% c' (e.g. '99%')."
                    )

    if str(job.get("niche", "")).lower() == "dufkon_space_lab" and scenes:
        last_narr = str(scenes[-1].get("narration", "")).lower()
        comment_bait = (
            "tell us in the comments",
            "tell us what you think",
            "leave your thoughts",
            "let us know in the comments",
            "drop your theory in the comments",
            "comment below",
        )
        for phrase in comment_bait:
            if phrase in last_narr:
                issues.append(f"Generic comment-bait ending banned in dufkon_space_lab: '{phrase}'.")
                break

    for s in scenes:
        q = str(s.get("stock_query", "")).lower()
        for bad in _OFFICE_BROLL_PHRASES:
            if bad in q:
                issues.append(f"Scene {s.get('index')} uses banned office/desk B-roll query '{bad}'.")
                break
    return issues


def _stem_token(tok: str) -> str:
    if len(tok) > 4 and tok.endswith("s") and not tok.endswith(("ss", "us", "is")):
        return tok[:-1]
    return tok


def extract_semantic_tokens(text: str) -> set[str]:
    """Extract normalized content words for semantic topic deduplication."""
    raw_words = re.findall(r"[a-z0-9]+", str(text or "").lower())
    tokens: set[str] = set()
    for w in raw_words:
        if len(w) <= 2 or w in _SEMANTIC_STOPWORDS:
            continue
        tokens.add(_stem_token(w))
    return tokens


def find_semantic_duplicate_topic(
    job_id: str,
    title: str,
    jobs_dir: Path,
    ledger_path: Path | None = None,
) -> str | None:
    """Detect saturated legacy clusters or high-overlap semantic duplicates across jobs and YouTube ledger."""
    tokens = extract_semantic_tokens(title)
    if not tokens:
        return None

    for cluster_tokens, cluster_name in _SATURATED_CLUSTERS:
        if cluster_tokens.issubset(tokens):
            if cluster_name == "earth_rings_like_saturn" and "earth" not in str(title).lower():
                continue
            return f"saturated_cluster:{cluster_name}"

    existing_items: list[tuple[str, str]] = []
    if jobs_dir.exists():
        for other_path in sorted(jobs_dir.glob("*/job.json")):
            other_id = other_path.parent.name
            if other_id == job_id:
                continue
            try:
                other = json.loads(other_path.read_text(encoding="utf-8"))
                existing_items.append((other_id, str(other.get("title", ""))))
            except Exception:
                continue

    resolved_ledger = ledger_path or (jobs_dir.parent / "PRODUCTION_LEDGER.json")
    if resolved_ledger.exists():
        try:
            ledger = json.loads(resolved_ledger.read_text(encoding="utf-8"))
            for rec in ledger.get("videos", []):
                rec_id = str(rec.get("job_id", ""))
                if rec_id == job_id or not rec_id.startswith("yt_remote_"):
                    continue
                existing_items.append((rec_id, str(rec.get("title", ""))))
        except Exception:
            pass

    for other_id, other_title in existing_items:
        other_tokens = extract_semantic_tokens(other_title)
        if not other_tokens:
            continue
        overlap = tokens & other_tokens
        union = tokens | other_tokens
        jaccard = len(overlap) / max(1, len(union))
        if len(overlap) >= 3 and jaccard >= 0.72:
            return f"{other_id} ({other_title})"
    return None


def _find_duplicate_narration(job_id: str, job: dict[str, Any], jobs_dir: Path) -> str | None:
    scenes = [str(s.get("narration", "")).strip().lower() for s in job.get("scenes", []) if s.get("narration")]
    if len(scenes) < 2:
        return None
    body_set = set(scenes[1:])
    for other_path in sorted(jobs_dir.glob("*/job.json")):
        if other_path.parent.name == job_id:
            continue
        try:
            other = json.loads(other_path.read_text(encoding="utf-8"))
        except Exception:
            continue
        other_scenes = {
            str(s.get("narration", "")).strip().lower()
            for s in other.get("scenes", [])
            if s.get("narration")
        }
        overlap = body_set & other_scenes
        if len(overlap) >= 2:
            return other_path.parent.name
    return None


def evaluate_job_spec(
    job_dir: Path,
    video_path: Path | None = None,
    check_duplicates: bool = True,
) -> dict[str, Any]:
    """Score an episode 0-100 across 5 rubric dimensions and return PASS / REWORK / DROP."""
    job_path = job_dir / "job.json"
    if not job_path.exists():
        return {
            "decision": "DROP",
            "score": 0,
            "reasons": ["Missing job.json"],
            "script_hash": "",
            "render_hash": None,
            "fallback_detected": False,
        }

    job = json.loads(job_path.read_text(encoding="utf-8"))
    job_id = job_dir.name
    scenes = job.get("scenes", [])
    title = str(job.get("title", "")).strip()
    description = str(job.get("description", "")).strip()
    full_narr = " ".join(str(s.get("narration", "")) for s in scenes)
    full_narr_lower = full_narr.lower()
    word_count = len(full_narr.split())

    reasons: list[str] = []
    banned = _load_banned_phrases()
    matched_banned = [b for b in banned if b in full_narr_lower]
    fallback_detected = bool(matched_banned)

    # 1. Hook (25 pts)
    hook_score = 25
    if not scenes:
        hook_score = 0
        reasons.append("No scenes defined.")
    else:
        s1 = str(scenes[0].get("narration", "")).strip().lower()
        if len(s1.split()) < 5:
            hook_score -= 10
            reasons.append("Scene 1 hook is too short (<5 words).")
        if any(p in s1 for p in ("in today's video", "have you ever wondered", "let's dive in")):
            hook_score -= 15
            reasons.append("Scene 1 hook uses banned AI intro cliché.")

    # 2. Originality & No AI Slop / Fallback / Semantic Duplicate (25 pts)
    orig_score = 25
    if matched_banned:
        orig_score = 0
        reasons.append(f"Blocked fallback/banned phrase detected: '{matched_banned[0]}'")
    if check_duplicates:
        dup_id = _find_duplicate_narration(job_id, job, job_dir.parent)
        if dup_id:
            orig_score = min(orig_score, 5)
            reasons.append(f"Duplicate narration detected (>=2 scenes match '{dup_id}').")
        if not (job_dir / "upload_receipt.json").exists():
            sem_dup = find_semantic_duplicate_topic(job_id, title, job_dir.parent)
            if sem_dup:
                orig_score = 0
                reasons.append(f"Semantic duplicate topic blocked (matches '{sem_dup}').")

    # 3. Scientific Specificity, Visual Relevance & Alignment (20 pts)
    sci_score = 20
    aligned, align_msg = _topic_alignment_ok(job_id, job)
    if not aligned:
        sci_score = 0
        reasons.append(align_msg)
    sci_issues = validate_science_and_visual_precision(job)
    if sci_issues:
        sci_score = 0
        reasons.extend(sci_issues)
    if len(scenes) < 4:
        sci_score = max(0, sci_score - 10)
        reasons.append(f"Too few scenes ({len(scenes)} < 4).")
    missing_queries = [s.get("index") for s in scenes if not str(s.get("stock_query", "")).strip()]
    if missing_queries:
        sci_score = max(0, sci_score - 5)
        reasons.append(f"Missing stock_query on scenes: {missing_queries}")

    # 4. Format, Persona & Title Integrity (15 pts)
    fmt_score = 15
    title_issues = validate_title_integrity(title)
    if title_issues:
        fmt_score = 0
        reasons.extend(title_issues)
    if "#shorts" not in description.lower():
        fmt_score = max(0, fmt_score - 3)
        reasons.append("Missing #Shorts tag in description.")
    if word_count < 45 or word_count > 140:
        fmt_score = max(0, fmt_score - 5)
        reasons.append(f"Word count {word_count} outside target 45-140 range.")
    resolved_layout = str(job.get("resolved_presenter_layout") or job.get("presenter_layout") or "fullscreen").lower()
    has_unsynced_presenter = resolved_layout in ("split", "hybrid") or any(
        bool(s.get("show_presenter", False)) for s in scenes
    )
    if has_unsynced_presenter:
        fmt_score = 0
        reasons.append(
            "Unsynced presenter layout ('split'/'hybrid' or show_presenter=true) is blocked to prevent lip-sync mismatch."
        )

    # 5. Compliance & Technical Media (15 pts)
    tech_score = 15
    render_hash: str | None = None
    manifest_path = job_dir / "media_manifest.json"
    if manifest_path.exists():
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            unresolved = [
                a.get("scene_index")
                for a in manifest.get("assets", [])
                if not a.get("commercial_allowed", True)
            ]
            if unresolved:
                tech_score = 0
                reasons.append(f"Unresolved commercial rights on scenes: {unresolved}")
        except Exception:
            pass

    if video_path is not None:
        if not video_path.exists():
            tech_score = 0
            reasons.append(f"Rendered video missing: {video_path}")
        else:
            try:
                info = probe_video(video_path)
                if info.width != 1080 or info.height != 1920:
                    tech_score = 0
                    reasons.append(f"Video resolution {info.width}x{info.height} != exact 1080x1920 Shorts standard.")
                if info.sample_aspect_ratio not in ("1:1", "1", "0:1", "") or (
                    info.display_aspect_ratio and info.display_aspect_ratio not in ("9:16", "0:1")
                ):
                    tech_score = 0
                    reasons.append(
                        f"Invalid aspect ratio (SAR={info.sample_aspect_ratio}, DAR={info.display_aspect_ratio}); expected SAR=1:1, DAR=9:16."
                    )
                if info.duration > 60.5 or info.duration < 10.0:
                    tech_score = max(0, tech_score - 10)
                    reasons.append(f"Duration {info.duration:.2f}s outside 10-60s Shorts window.")
                # Check trailing 2 seconds for unintended black-frame export glitches
                if info.duration > 3.0:
                    import subprocess

                    tail_start = max(0.0, info.duration - 2.0)
                    bd_res = subprocess.run(
                        [
                            "ffmpeg",
                            "-ss",
                            f"{tail_start:.2f}",
                            "-i",
                            str(video_path),
                            "-vf",
                            "blackdetect=d=0.8:pix_th=0.10",
                            "-an",
                            "-f",
                            "null",
                            "-",
                        ],
                        capture_output=True,
                        text=True,
                    )
                    if "black_start:" in (bd_res.stderr or ""):
                        tech_score = 0
                        reasons.append("Unintended trailing black frame (>=0.8s) detected in final 2 seconds.")
                render_hash = compute_file_sha256(video_path)
            except Exception as exc:
                tech_score = 0
                reasons.append(f"ffprobe failed: {exc}")

    total_score = max(0, min(100, hook_score + orig_score + sci_score + fmt_score + tech_score))

    if fallback_detected or not aligned or tech_score == 0 or sci_score == 0 or fmt_score == 0 or orig_score == 0:
        decision = "DROP" if fallback_detected else "REWORK"
    elif total_score >= 80:
        decision = "PASS"
    else:
        decision = "REWORK"

    return {
        "job_id": job_id,
        "decision": decision,
        "score": total_score,
        "reasons": reasons,
        "script_hash": compute_script_hash(job),
        "render_hash": render_hash,
        "fallback_detected": fallback_detected,
    }


def validate_job_for_publish(
    job_dir: Path,
    video_path: Path,
    db_path: Path | None = None,
) -> dict[str, Any]:
    """Hard gate called right before any YouTube upload. Raises ValueError if not PASS."""
    report = evaluate_job_spec(job_dir=job_dir, video_path=video_path, check_duplicates=True)
    report_path = job_dir / "qc_report.json"
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")

    try:
        record_qc_result(
            episode_id=job_dir.name,
            revision=1,
            render_hash=report.get("render_hash"),
            score=int(report["score"]),
            decision=str(report["decision"]),
            reasons=list(report["reasons"]),
            db_path=db_path,
        )
    except Exception:
        pass

    if report["decision"] != "PASS":
        joined = "; ".join(report["reasons"]) or f"score={report['score']}"
        raise ValueError(f"QC_GATE_BLOCKED ({report['decision']}, score={report['score']}): {joined}")
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description="Run 100-point Critic QC Gate on Dufkon Shorts jobs.")
    parser.add_argument("--job", type=Path, help="Path to a specific job directory or job.json")
    parser.add_argument("--audit-all", action="store_true", help="Audit all jobs under jobs/")
    parser.add_argument("--db", type=Path, default=None, help="Optional SQLite DB path")
    args = parser.parse_args()

    if args.audit_all:
        jobs_dir = REPO_ROOT / "jobs"
        counts = {"PASS": 0, "REWORK": 0, "DROP": 0}
        for jp in sorted(jobs_dir.glob("*/job.json")):
            jdir = jp.parent
            mp4 = REPO_ROOT / "output" / f"{jdir.name}_shorts.mp4"
            res = evaluate_job_spec(jdir, video_path=mp4 if mp4.exists() else None)
            counts[res["decision"]] = counts.get(res["decision"], 0) + 1
            try:
                record_qc_result(
                    episode_id=jdir.name,
                    revision=1,
                    render_hash=res.get("render_hash"),
                    score=int(res["score"]),
                    decision=str(res["decision"]),
                    reasons=list(res["reasons"]),
                    db_path=args.db,
                )
            except Exception:
                pass
            summary_reason = res["reasons"][0] if res["reasons"] else "OK"
            print(f"{jdir.name:34} | {res['decision']:6} | {res['score']:3}/100 | {summary_reason}")
        print(f"\nSummary: PASS={counts['PASS']} | REWORK={counts['REWORK']} | DROP={counts['DROP']}")
        return

    if args.job:
        jdir = args.job.parent if args.job.name == "job.json" else args.job
        mp4 = REPO_ROOT / "output" / f"{jdir.name}_shorts.mp4"
        res = evaluate_job_spec(jdir, video_path=mp4 if mp4.exists() else None)
        print(json.dumps(res, indent=2, ensure_ascii=False))
        if res["decision"] != "PASS":
            raise SystemExit(1)
        return

    parser.print_help()


if __name__ == "__main__":
    main()
