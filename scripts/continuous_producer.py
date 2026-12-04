"""Continuous YouTube Shorts production and scheduling daemon.

Maintains a rolling buffer of scheduled Shorts on the Dufkon channel.
Falls back seamlessly to public-domain NASA/Wikimedia archives, Edge-TTS voices,
and AI topic generation so production never stops.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import shutil
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

from dotenv import load_dotenv

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        try:
            _stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass

from assemble_short import assemble_short, resolve_scene_media  # noqa: E402
from db import acquire_job_lease, release_job_lease  # noqa: E402
from fetch_media import fetch_missing_media  # noqa: E402
from generate_audio import build_audio_and_captions  # noqa: E402
from generate_job import generate_short_job, slugify  # noqa: E402
from qc_gate import evaluate_job_spec  # noqa: E402
from schedule_batch import (  # noqa: E402
    collect_taken_slots,
    generate_publish_slots,
    parse_tz_offset,
    schedule_and_upload_immediately,
    sync_production_ledger,
)
from googleapiclient.errors import HttpError  # noqa: E402
from upload_video import YouTubeUploadLimitError  # noqa: E402
from youtube_auth import load_policy  # noqa: E402

REPO_ROOT = SCRIPTS_DIR.parent
JOBS_DIR = REPO_ROOT / "jobs"
OUTPUT_DIR = REPO_ROOT / "output"
DAEMON_LOG_PATH = REPO_ROOT / "producer_daemon.log"
UPLOAD_COOLDOWN_PATH = JOBS_DIR / ".upload_limit_cooldown.json"

load_dotenv(REPO_ROOT / ".env")


def log_daemon(msg: str) -> None:
    """Print message and append timestamped UTF-8 entry to producer_daemon.log."""
    print(msg, flush=True)
    try:
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with DAEMON_LOG_PATH.open("a", encoding="utf-8") as lf:
            lf.write(f"[{ts}] {msg}\n")
    except Exception:
        pass

CURATED_TOPIC_QUEUE = [
    # --- PILLAR 2: Ancient Historical & Mythological Forensic Reconstruction (ancient_history_mythology) ---
    {
        "id": "hist_01_cleopatra_real_face",
        "niche": "ancient_history_mythology",
        "topic": "What Cleopatra VII REALLY Looked Like According To Her Own Ancient Coins & Roman Busts",
    },
    {
        "id": "hist_02_tutankhamun_ct_scan",
        "niche": "ancient_history_mythology",
        "topic": "King Tutankhamun's Real Face: Golden Mask vs. 2005 CT-Scan Forensic Reconstruction",
    },
    {
        "id": "hist_03_polychrome_greek_statues",
        "niche": "ancient_history_mythology",
        "topic": "Why Ancient Greek & Roman White Marble Statues Were Actually Painted In Vivid Colors (UV Polychromy)",
    },
    {
        "id": "hist_04_greek_gods_anthropology",
        "niche": "ancient_history_mythology",
        "topic": "What Ancient Greek Gods Would REALLY Look Like Based On Bronze Age Mediterranean Anthropology",
    },
    {
        "id": "hist_05_julius_caesar_tusculum",
        "niche": "ancient_history_mythology",
        "topic": "Julius Caesar's True Face: The Tusculum Marble Bust Sculpted While He Was Still Alive",
    },
    {
        "id": "hist_06_ramesses_ii_forensic",
        "niche": "ancient_history_mythology",
        "topic": "Ramesses II At Age 90: Forensic Craniofacial Reconstruction Of Egypt's Greatest Pharaoh",
    },
    {
        "id": "hist_07_nefertiti_berlin_bust",
        "niche": "ancient_history_mythology",
        "topic": "What Queen Nefertiti Actually Looked Like Behind The 3,300-Year-Old CT-Scanned Berlin Bust",
    },
    {
        "id": "hist_08_alexander_the_great_real",
        "niche": "ancient_history_mythology",
        "topic": "Alexander The Great's Real Appearance: Heterochromia Eyes, Battle Scars & Hellenistic Bronzes",
    },
    {
        "id": "hist_09_spartan_warriors_armor",
        "niche": "ancient_history_mythology",
        "topic": "What Spartan Warriors Actually Looked Like In Battle (Hollywood's 300 vs. Archaeological Bronze Armor)",
    },
    {
        "id": "hist_10_roman_gladiator_bones",
        "niche": "ancient_history_mythology",
        "topic": "What A Real Roman Gladiator's Body Looked Like (Forensic Bone Analysis From The Ephesus Graveyard)",
    },
    {
        "id": "hist_11_jericho_plastered_skulls",
        "niche": "ancient_history_mythology",
        "topic": "The 9,000-Year-Old Jericho Plastered Skulls: Forensic Reconstruction Of The Oldest Faces In History",
    },
    {
        "id": "hist_12_hannibal_barca_coins",
        "niche": "ancient_history_mythology",
        "topic": "What Hannibal Barca Really Looked Like: Reconstructing Rome's Greatest Rival From Carthaginian Coins",
    },
    # --- PILLAR 1: Extreme Science & Cosmic What-If (extreme_science) ---
    {
        "id": "batch_05_black_hole_fall",
        "niche": "extreme_science",
        "topic": "What Happens If You Fall Into a Black Hole? (Spaghettification & Time Freeze)",
    },
    {
        "id": "batch_06_absolute_zero",
        "niche": "extreme_science",
        "topic": "What Happens When Matter Reaches Absolute Zero? (Superfluids & Quantum Freezing)",
    },
    {
        "id": "batch_07_neutron_star",
        "niche": "extreme_science",
        "topic": "What If A Teaspoon of Neutron Star Landed On Earth? (Massive Gravitational Impact)",
    },
    {
        "id": "batch_08_rogue_planet",
        "niche": "extreme_science",
        "topic": "What If A Rogue Planet Entered Our Solar System? (Gravitational Catastrophe)",
    },
    {
        "id": "batch_09_lightning_strike",
        "niche": "extreme_science",
        "topic": "What Actually Happens When Lightning Strikes An Airplane? (Faraday Shielding)",
    },
    {
        "id": "batch_10_magnetar_burst",
        "niche": "extreme_science",
        "topic": "The Deadliest Star In The Universe: What A Magnetar Would Do To Earth",
    },
    {
        "id": "batch_11_oxygen_vanish",
        "niche": "extreme_science",
        "topic": "What If All Oxygen Disappeared For Just 5 Seconds? (Concrete Collapse & Dark Sky)",
    },
    {
        "id": "batch_12_earth_core_cools",
        "niche": "extreme_science",
        "topic": "What If The Earth's Core Suddenly Froze Solid? (Loss of Magnetic Shield)",
    },
    {
        "id": "batch_13_speed_of_light_needle",
        "niche": "extreme_science",
        "topic": "What If A Sewing Needle Hit Earth At 99% The Speed Of Light? (Relativistic Impact)",
    },
    {
        "id": "batch_14_jupiter_swallows_earth",
        "niche": "extreme_science",
        "topic": "What Would You See If You Fell Inside Jupiter's Atmosphere? (Metallic Hydrogen Ocean)",
    },
    {
        "id": "batch_15_sun_becomes_black_hole",
        "niche": "extreme_science",
        "topic": "What If The Sun Instantly Turned Into A Black Hole Of The Same Mass?",
    },
    {
        "id": "batch_16_ocean_drains_mariana",
        "niche": "extreme_science",
        "topic": "What If A 10-Meter Drain Opened At The Bottom Of The Mariana Trench?",
    },
    {
        "id": "batch_17_gamma_ray_burst",
        "niche": "extreme_science",
        "topic": "What If A Gamma-Ray Burst Hit Earth From 1,000 Light-Years Away?",
    },
    {
        "id": "batch_18_gravity_doubles",
        "niche": "extreme_science",
        "topic": "What If Earth's Gravity Suddenly Doubled Right Now? (Structural & Human Collapse)",
    },
    {
        "id": "batch_19_venus_terraforming",
        "niche": "extreme_science",
        "topic": "What Happens To A Human Body On Venus Without A Spacesuit? (Crushed & Melted In 1 Second)",
    },
    {
        "id": "batch_20_false_vacuum_decay",
        "niche": "extreme_science",
        "topic": "The Scariest Theory In Physics: What Is False Vacuum Decay? (Deleting Reality At Light Speed)",
    },
    {
        "id": "batch_21_supervolcano_yellowstone",
        "niche": "extreme_science",
        "topic": "What If Yellowstone Supervolcano Erupted At Full Category 8 Power Today?",
    },
    {
        "id": "batch_22_time_stops_1_minute",
        "niche": "extreme_science",
        "topic": "What Would Actually Happen According To Physics If Time Stopped For Everyone Except You?",
    },
    {
        "id": "batch_23_earth_rings_saturn",
        "niche": "extreme_science",
        "topic": "What If Earth Had Giant Ice Rings Like Saturn? (Sky View & Meteor Storms)",
    },
    {
        "id": "batch_24_antimatter_gram",
        "niche": "extreme_science",
        "topic": "What If Just One Gram Of Antimatter Touched The Ground In Your City?",
    },
    {
        "id": "batch_25_titan_methane_rain",
        "niche": "extreme_science",
        "topic": "What Is It Like To Stand In A Liquid Methane Rainstorm On Saturn's Moon Titan?",
    },
    {
        "id": "sci_26_carrington_solar_superflare",
        "niche": "extreme_science",
        "topic": "What If A Carrington-Class Solar Superflare Hit Modern Earth's Power Grid Today?",
    },
    {
        "id": "sci_27_mars_replaces_moon",
        "niche": "extreme_science",
        "topic": "What If Mars Replaced Our Moon At The Exact Same Orbital Distance?",
    },
    {
        "id": "sci_28_pure_oxygen_atmosphere",
        "niche": "extreme_science",
        "topic": "What If Earth's Atmosphere Suddenly Turned Into 100% Pure Oxygen?",
    },
    {
        "id": "sci_29_europa_subsurface_ocean",
        "niche": "extreme_science",
        "topic": "What Would You Encounter Diving 100 Kilometers Deep Into Europa's Hidden Ocean?",
    },
    {
        "id": "sci_30_white_dwarf_surface",
        "niche": "extreme_science",
        "topic": "What Happens To Atomic Matter On The Crushing Surface Of A White Dwarf Star?",
    },
]


def count_booked_future_days(tz_offset: str = "+07:00") -> tuple[int, datetime | None]:
    """Return (count of future booked slots, latest scheduled datetime)."""
    tz = parse_tz_offset(tz_offset)
    now = datetime.now(tz)
    booked_dts: list[datetime] = []

    for receipt_path in JOBS_DIR.glob("*/upload_receipt.json"):
        try:
            data = json.loads(receipt_path.read_text(encoding="utf-8"))
        except Exception:
            continue
        if data.get("published_immediately"):
            continue
        pub_raw = data.get("publish_at")
        if not pub_raw:
            continue
        try:
            dt = datetime.fromisoformat(str(pub_raw).replace("Z", "+00:00")).astimezone(tz)
            if dt > now:
                booked_dts.append(dt)
        except ValueError:
            continue

    if not booked_dts:
        return 0, None
    booked_dts.sort()
    return len(booked_dts), booked_dts[-1]


def has_valid_upload_receipt(job_dir: Path) -> bool:
    """Return True only if the job has been uploaded/scheduled and has a valid YouTube video_id."""
    receipt_path = job_dir / "upload_receipt.json"
    if not receipt_path.exists():
        return False
    try:
        data = json.loads(receipt_path.read_text(encoding="utf-8"))
        return bool(data.get("video_id"))
    except Exception:
        return False


def _choose_next_pillar(preferred_niche: str = "auto") -> str:
    """Alternate 50/50 between extreme_science and ancient_history_mythology when preferred_niche='auto'."""
    if preferred_niche in ("extreme_science", "ancient_history_mythology"):
        return preferred_niche

    # Check the most recently created/uploaded job's niche to alternate cleanly 1:1
    latest_time = -1.0
    latest_niche = "extreme_science"
    ancient_count = 0
    science_count = 0
    for job_path in JOBS_DIR.glob("*/job.json"):
        try:
            data = json.loads(job_path.read_text(encoding="utf-8"))
            n = str(data.get("niche", "extreme_science")).lower()
            is_anc = any(k in n for k in ("ancient", "history", "myth")) or job_path.parent.name.startswith("hist_")
            if is_anc:
                ancient_count += 1
            else:
                science_count += 1
            mtime = job_path.stat().st_mtime
            if mtime > latest_time:
                latest_time = mtime
                latest_niche = "ancient_history_mythology" if is_anc else "extreme_science"
        except Exception:
            continue

    if ancient_count == 0:
        return "ancient_history_mythology"
    return "extreme_science" if latest_niche == "ancient_history_mythology" else "ancient_history_mythology"


def discover_next_topic(preferred_niche: str = "auto") -> tuple[str, str, str]:
    """Find any unscheduled existing job first (zero orphan guarantee), then next dual-pillar curated or dynamic topic."""
    # 1. Zero-orphan priority: check if any existing job folder lacks a valid upload_receipt.json
    for job_path in sorted(JOBS_DIR.glob("*/job.json")):
        job_dir = job_path.parent
        if not has_valid_upload_receipt(job_dir):
            try:
                job_data = json.loads(job_path.read_text(encoding="utf-8"))
                topic_title = str(job_data.get("title") or job_dir.name)
                job_niche = str(job_data.get("niche") or "extreme_science")
            except Exception:
                topic_title = job_dir.name
                job_niche = "ancient_history_mythology" if job_dir.name.startswith("hist_") else "extreme_science"
            print(f"🔎 [Zero-Orphan Recovery] Found existing unscheduled job '{job_dir.name}' ({job_niche}). Scheduling it first!")
            return job_dir.name, topic_title, job_niche

    target_niche = _choose_next_pillar(preferred_niche)
    uploaded_job_ids = {p.name for p in JOBS_DIR.iterdir() if p.is_dir() and has_valid_upload_receipt(p)}

    # 2. First search curated queue matching target_niche, then any remaining curated item
    for item in CURATED_TOPIC_QUEUE:
        if item["id"] not in uploaded_job_ids and item.get("niche", "extreme_science") == target_niche:
            return item["id"], item["topic"], target_niche

    if preferred_niche == "auto":
        for item in CURATED_TOPIC_QUEUE:
            if item["id"] not in uploaded_job_ids:
                return item["id"], item["topic"], item.get("niche", "extreme_science")

    # 3. Fallback to dynamic Gemini generation if curated list for target_niche is exhausted
    print(f"[Producer] Curated topics for '{target_niche}' exhausted. Generating fresh viral topic...")
    existing_titles: list[str] = []
    for jp in sorted(JOBS_DIR.glob("*/job.json")):
        try:
            existing_titles.append(str(json.loads(jp.read_text(encoding="utf-8")).get("title", jp.parent.name)))
        except Exception:
            existing_titles.append(jp.parent.name)
    avoid_block = "; ".join(existing_titles[-25:])

    topic_text = ""
    try:
        from google import genai

        api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
        if api_key:
            client = genai.Client(api_key=api_key)
            if target_niche == "ancient_history_mythology":
                prompt_text = (
                    "Suggest ONE viral YouTube Shorts topic about forensic/archaeological reconstruction of an ancient historical ruler, "
                    "mythological deity, or ancient artifact ('What X REALLY Looked Like' based on CT scans, coins, or sculptures). "
                    f"Must NOT overlap with existing topics: [{avoid_block}]. "
                    "Output ONLY the topic title as a single plain text line."
                )
            else:
                prompt_text = (
                    "Suggest ONE mind-bending, viral scientific 'what-if' or extreme physics question for YouTube Shorts. "
                    f"Must NOT overlap with existing topics: [{avoid_block}]. "
                    "Output ONLY the question as a single plain text line."
                )
            resp = client.interactions.create(
                model="gemini-3.5-flash",
                input=prompt_text,
            )
            topic_text = resp.output_text.strip().strip('"').strip("'")
    except Exception as exc:
        print(f"[Warn] Dynamic topic generation fallback: {exc}")

    if not topic_text:
        if target_niche == "ancient_history_mythology":
            dynamic_pool = [
                "What Emperor Augustus Really Looked Like Behind His Idealized Roman Marble Statues",
                "Queen Zenobia Of Palmyra: Forensic Reconstruction Of The Empress Who Defied Rome",
                "What Viking Berserkers Actually Looked Like According To Scandinavian Bog Burials",
                "Cyrus The Great: Reconstructing The Founder Of Persia From Pasargadae Reliefs",
            ]
        else:
            dynamic_pool = [
                "What If A Carrington-Class Solar Superflare Hit Modern Earth Today?",
                "What If Mars Replaced Our Moon At The Same Orbital Distance?",
                "What If You Opened A Window On The International Space Station?",
                "What Happens To Matter On The Surface Of A White Dwarf Star?",
            ]
        topic_text = dynamic_pool[len(uploaded_job_ids) % len(dynamic_pool)]

    prefix = "hist" if target_niche == "ancient_history_mythology" else "batch"
    job_id = f"{prefix}_{len(uploaded_job_ids) + 1:02d}_{slugify(topic_text)[:28]}"
    return job_id, topic_text, target_niche


def cleanup_job_intermediates(job_dir: Path) -> None:
    """Remove temporary clips/ and build/ directories once a job is uploaded to YouTube."""
    if not has_valid_upload_receipt(job_dir):
        return
    for sub in ("clips", "build"):
        target = job_dir / sub
        if target.exists():
            shutil.rmtree(target, ignore_errors=True)


def produce_and_schedule_single_job(
    job_id: str,
    topic: str,
    niche: str = "extreme_science",
    dry_run: bool = False,
    bgm_path: Path | None = None,
) -> str | None:
    """Execute end-to-end production for one Short job and immediately schedule it on YouTube."""
    job_dir = JOBS_DIR / job_id
    job_path = job_dir / "job.json"

    print(f"\n=======================================================")
    print(f"🎬 [PRODUCER] Starting Job: {job_id} | Niche: {niche}")
    print(f"📖 Topic: {topic}")
    print(f"=======================================================")

    # 1. Generate or Load Job Spec
    if not job_path.exists():
        print(f"[Step 1/5] Generating job spec with Gemini Free Tier (niche={niche})...")
        generate_short_job(topic=topic, job_id=job_id, language="en", niche=niche)
    else:
        print("[Step 1/5] Existing job spec found.")

    qc_pre = evaluate_job_spec(job_dir, video_path=None)
    if qc_pre["decision"] != "PASS":
        raise RuntimeError(f"Pre-render QC blocked {job_id} ({qc_pre['decision']}, score={qc_pre['score']}): {qc_pre['reasons']}")

    job = json.loads(job_path.read_text(encoding="utf-8"))

    # 2. Audio & Captions Synthesis
    manifest_path = job_dir / "build" / "audio_manifest.json"
    if not manifest_path.exists():
        print("[Step 2/5] Synthesizing dual-speaker Edge-TTS voices & synchronized karaoke captions...")
        asyncio.run(build_audio_and_captions(job_path))
    else:
        print("[Step 2/5] Audio & captions already exist.")

    # 3. Media Acquisition with Multi-Tier Fallback
    print("[Step 3/5] Verifying visual assets (NASA -> Wikimedia -> Stock)...")
    fetch_missing_media(job_path, source="auto", overwrite=False)

    for scene in job.get("scenes", []):
        rel = str(scene["clip_file"])
        if resolve_scene_media(job_dir, rel) is None:
            raise RuntimeError(f"Failed to acquire visual media for scene {scene['index']} ({rel})")

    # 4. Assembly & Video Rendering
    final_mp4 = OUTPUT_DIR / f"{job_id}_shorts.mp4"
    if not final_mp4.exists():
        print(f"[Step 4/5] Assembling 1080x1920 Short (Lanczos + CAS 0.45 + Split-Screen Presenters)...")
        final_mp4 = assemble_short(job_path, bgm_path=bgm_path)
    else:
        print(f"[Step 4/5] Master Short video already rendered: {final_mp4}")

    # 5. Immediate YouTube Scheduling & Ledger Update
    print("[Step 5/5] Immediately uploading & scheduling on YouTube (Dufkon)...")
    receipt = schedule_and_upload_immediately(
        job_path=job_path,
        final_mp4=final_mp4,
        dry_run=dry_run,
    )
    if receipt and receipt.get("video_id"):
        if not dry_run:
            cleanup_job_intermediates(job_dir)
        return str(receipt["video_id"])
    return None


def _get_upload_cooldown_until() -> datetime | None:
    if not UPLOAD_COOLDOWN_PATH.exists():
        return None
    try:
        data = json.loads(UPLOAD_COOLDOWN_PATH.read_text(encoding="utf-8"))
        until = datetime.fromisoformat(str(data["retry_after"]))
        if until > datetime.now(timezone.utc):
            return until
        UPLOAD_COOLDOWN_PATH.unlink(missing_ok=True)
    except Exception:
        pass
    return None


def _set_upload_cooldown(hours: int = 12) -> None:
    """Defer YouTube uploads until the next UTC/local window when daily upload limit is hit."""
    retry_after = datetime.now(timezone.utc) + timedelta(hours=hours)
    try:
        UPLOAD_COOLDOWN_PATH.parent.mkdir(parents=True, exist_ok=True)
        UPLOAD_COOLDOWN_PATH.write_text(
            json.dumps({"retry_after": retry_after.isoformat(), "reason": "uploadLimitExceeded"}, indent=2),
            encoding="utf-8",
        )
    except Exception:
        pass


def _is_upload_limit_error(exc: Exception) -> bool:
    """Return True when exc represents YouTube API daily uploadLimitExceeded/quotaExceeded."""
    if isinstance(exc, YouTubeUploadLimitError):
        return True
    if isinstance(exc, HttpError):
        raw_status = getattr(getattr(exc, "resp", None), "status", None)
        try:
            status = int(raw_status) if raw_status is not None else None
        except (TypeError, ValueError):
            status = None
        content = getattr(exc, "content", b"")
        content_text = content.decode("utf-8", errors="ignore") if isinstance(content, (bytes, bytearray)) else str(content)
        err_text = f"{exc}\n{content_text}"
        if status in (400, 403) and ("uploadLimitExceeded" in err_text or "quotaExceeded" in err_text):
            return True
    return False


def sweep_unscheduled_ready_outputs(
    dry_run: bool = False,
    min_delay: int = 120,
    limit: int = 2,
) -> tuple[int, bool]:
    """Immediately upload & schedule any already-rendered Short MP4 that passes QC and lacks a receipt.

    Returns (scheduled_count, hit_daily_limit).
    """
    scheduled = 0
    for job_path in sorted(JOBS_DIR.glob("*/job.json")):
        if scheduled >= limit:
            break
        job_dir = job_path.parent
        if has_valid_upload_receipt(job_dir):
            continue
        final_mp4 = OUTPUT_DIR / f"{job_dir.name}_shorts.mp4"
        if final_mp4.exists():
            qc_res = evaluate_job_spec(job_dir, video_path=final_mp4)
            if qc_res["decision"] != "PASS":
                print(f"⛔ [QC Sweep Skip] {job_dir.name}: {qc_res['decision']} ({qc_res['score']}/100) - {qc_res['reasons']}")
                continue
            print(f"⚡ [Zero-Orphan Sweep] Found rendered MP4 without YouTube schedule: {final_mp4.name}")
            try:
                receipt = schedule_and_upload_immediately(job_path=job_path, final_mp4=final_mp4, dry_run=dry_run)
            except (YouTubeUploadLimitError, HttpError) as exc:
                if _is_upload_limit_error(exc):
                    log_daemon(f"⏸️ [YouTube Daily Limit] Sweep paused until next day (pending MP4 kept): {exc}")
                    _set_upload_cooldown(hours=12)
                    return scheduled, True
                raise
            if receipt and receipt.get("video_id"):
                scheduled += 1
                if not dry_run and scheduled < limit:
                    time.sleep(min_delay)
    return scheduled, False


def run_producer_cycle(
    target_buffer_days: int = 7,
    batch_limit: int = 2,
    dry_run: bool = False,
    bgm_path: Path | None = None,
    preferred_niche: str = "auto",
    force_produce: int = 0,
) -> int:
    """Sweep any unscheduled outputs first, then produce & immediately schedule new Shorts until buffer is full."""
    policy = load_policy()
    sched = policy.get("schedule_defaults", {})
    tz_offset = sched.get("timezone_offset", "+07:00")
    daily_slots = list(sched.get("daily_slots", ["19:00"]))
    slots_per_day = max(1, len(daily_slots))
    target_slots = target_buffer_days * slots_per_day
    limits = policy.get("rate_limits", {})
    min_delay = int(limits.get("min_delay_seconds_between_uploads", 120))
    worker_id = f"producer_{os.getpid()}"

    if not dry_run:
        cooldown_until = _get_upload_cooldown_until()
        if cooldown_until is not None:
            log_daemon(
                f"⏸️ [YouTube Daily Limit Cooldown] Skipping uploads until {cooldown_until.astimezone(parse_tz_offset(tz_offset)).isoformat()}."
            )
            sync_production_ledger()
            return 0

    # Always sweep any rendered-but-unscheduled MP4 first (capped by batch_limit)
    swept, hit_limit = sweep_unscheduled_ready_outputs(dry_run=dry_run, min_delay=min_delay, limit=batch_limit)
    if hit_limit:
        sync_production_ledger()
        return swept

    booked_count, latest_dt = count_booked_future_days(tz_offset)
    log_daemon(
        f"📊 [STATUS] Current Buffer: {booked_count}/{target_slots} scheduled Shorts "
        f"({slots_per_day} slots/day: {', '.join(sorted(daily_slots))} | Latest: {latest_dt.isoformat() if latest_dt else 'None'})."
    )

    deficit = max(target_slots - booked_count, force_produce)
    if deficit <= 0:
        log_daemon(f"✨ Buffer is fully stocked ({booked_count} >= {target_slots} slots / {target_buffer_days} days). Syncing ledger...")
        sync_production_ledger()
        return swept

    remaining_budget = max(0, batch_limit - swept)
    to_produce = min(deficit, remaining_budget)
    if to_produce == 0:
        sync_production_ledger()
        return swept

    log_daemon(
        f"🚀 Producing & immediately scheduling {to_produce} new Short(s) in this cycle "
        f"(niche_mode={preferred_niche}, deficit={deficit})..."
    )

    produced = swept
    errors = 0
    for idx in range(to_produce):
        job_id, topic, niche = discover_next_topic(preferred_niche=preferred_niche)
        if not acquire_job_lease(job_id, stage="produce", owner=worker_id, ttl_seconds=1800):
            log_daemon(f"🔒 [Lease Busy] Skipping {job_id}: active lease held by another worker.")
            continue
        try:
            vid = produce_and_schedule_single_job(
                job_id=job_id,
                topic=topic,
                niche=niche,
                dry_run=dry_run,
                bgm_path=bgm_path,
            )
            if vid:
                produced += 1
                log_daemon(f"✅ Scheduled {job_id} ({niche}) -> Video ID: {vid}")
                release_job_lease(job_id, stage="produce", owner=worker_id)
                if idx + 1 < to_produce and not dry_run:
                    log_daemon(f"⏳ Cooling down for {min_delay}s per YouTube API rate limit...")
                    time.sleep(min_delay)
        except (YouTubeUploadLimitError, HttpError) as exc:
            if _is_upload_limit_error(exc):
                release_job_lease(job_id, stage="produce", owner=worker_id, last_error="YouTube daily upload limit reached")
                log_daemon(f"⏸️ [YouTube Daily Limit] Deferring {job_id} (rendered video kept pending) and stopping uploads for today: {exc}")
                _set_upload_cooldown(hours=12)
                break
            errors += 1
            release_job_lease(job_id, stage="produce", owner=worker_id, last_error=str(exc))
            log_daemon(f"❌ Error producing {job_id}: {exc}")
            import traceback

            traceback.print_exc()
            continue
        except Exception as exc:
            errors += 1
            release_job_lease(job_id, stage="produce", owner=worker_id, last_error=str(exc))
            log_daemon(f"❌ Error producing {job_id}: {exc}")
            import traceback

            traceback.print_exc()
            continue

    sync_production_ledger()
    if produced == 0 and errors > 0:
        raise RuntimeError(f"Producer cycle failed all {errors} attempted job(s) with 0 Shorts produced.")
    return produced


def main() -> None:
    parser = argparse.ArgumentParser(description="Continuous YouTube Shorts automated production loop.")
    parser.add_argument("--target-buffer-days", type=int, default=7, help="Minimum days of scheduled buffer")
    parser.add_argument("--batch-limit", type=int, default=2, help="Max videos to produce per cycle (safe default: 2)")
    parser.add_argument(
        "--niche",
        choices=["auto", "extreme_science", "ancient_history_mythology"],
        default="auto",
        help="Content pillar selection ('auto' alternates 50/50 between extreme_science and ancient_history_mythology)",
    )
    parser.add_argument("--force-produce", type=int, default=0, help="Force produce N new Shorts even if buffer is full")
    parser.add_argument("--loop", action="store_true", help="Run indefinitely in a continuous loop")
    parser.add_argument("--interval", type=int, default=3600, help="Seconds between loop checks (default: 3600s)")
    parser.add_argument("--dry-run", action="store_true", help="Dry run without uploading")
    parser.add_argument("--bgm", type=Path, default=None, help="Optional background music file")
    args = parser.parse_args()

    print("🤖 YouTube Shorts Continuous Production Daemon Started (Dual-Pillar Engine).")
    print(
        f"🎯 Target Buffer: {args.target_buffer_days} days | Niche Mode: {args.niche} | "
        f"Mode: {'Infinite Loop' if args.loop else 'Single Pass'}\n"
    )

    while True:
        try:
            run_producer_cycle(
                target_buffer_days=args.target_buffer_days,
                batch_limit=args.batch_limit,
                dry_run=args.dry_run,
                bgm_path=args.bgm.resolve() if args.bgm else None,
                preferred_niche=args.niche,
                force_produce=args.force_produce,
            )
        except Exception as err:
            print(f"⚠️ Unexpected error in producer cycle: {err}")

        if not args.loop:
            break

        print(f"\n💤 Sleeping for {args.interval}s until next check...")
        time.sleep(args.interval)


if __name__ == "__main__":
    main()
