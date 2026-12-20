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
from generate_job import generate_short_job, sanitize_short_title, slugify  # noqa: E402
from qc_gate import evaluate_job_spec, find_semantic_duplicate_topic  # noqa: E402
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

DUFKON_SPACE_LAB_QUEUE = [
    {
        "id": "spacelab_a1_moon_hammer_feather",
        "niche": "dufkon_space_lab",
        "story_mode": "type_a_predict",
        "prop_object": "hammer and feather",
        "next_episode_hook": "Next, listen to what a microphone picked up on Mars.",
        "topic": "Which Hits the Moon First, a Hammer or a Feather?",
        "brief_context": "Apollo 15 Moon drop experiment (NASA): compare Earth air resistance vs. lunar near-vacuum; freeze-frame horizontal line at touchdown before explaining equal gravitational acceleration.",
    },
    {
        "id": "spacelab_b1_mars_microphone",
        "niche": "dufkon_space_lab",
        "story_mode": "type_b_evidence",
        "prop_object": "microphone",
        "next_episode_hook": "Now take that microphone to the Moon. What could it pick up there?",
        "topic": "What Did a Microphone Hear on Mars?",
        "brief_context": "NASA Perseverance SuperCam microphone: open with Martian wind/laser audio + waveform for muted viewers; explain thin CO2 atmosphere attenuating high pitches quickly.",
    },
    {
        "id": "spacelab_a2_moon_mic_bell",
        "niche": "dufkon_space_lab",
        "story_mode": "type_a_predict",
        "prop_object": "microphone and bell",
        "next_episode_hook": "Next, test what actually fills the lakes on Titan.",
        "topic": "Could That Mic Hear a Bell on the Moon?",
        "brief_context": "NASA Moon facts: explicitly distinguish zero airborne sound through lunar near-vacuum vs. mechanical vibrations conducted through solid ground or spacesuit contact.",
    },
    {
        "id": "spacelab_b2_titan_lakes",
        "niche": "dufkon_space_lab",
        "story_mode": "type_b_evidence",
        "prop_object": "probe sampler",
        "next_episode_hook": "Next, watch which way the Sun rises on Venus.",
        "topic": "What Fills Titan's Lakes?",
        "brief_context": "NASA Cassini/Huygens Titan facts: lakes and rain are liquid methane and ethane (~94 K / -290 F), NEVER call it gasoline.",
    },
    {
        "id": "spacelab_a3_venus_sunrise",
        "niche": "dufkon_space_lab",
        "story_mode": "type_a_predict",
        "prop_object": "compass and sky tracker",
        "next_episode_hook": "Next, see where a probe would actually land on Jupiter.",
        "topic": "Which Way Would the Sun Rise on Venus?",
        "brief_context": "NASA Venus facts: retrograde axial rotation causes the Sun to rise in the west and set in the east, with one Venus solar day lasting ~117 Earth days.",
    },
    {
        "id": "spacelab_b3_jupiter_probe_landing",
        "niche": "dufkon_space_lab",
        "story_mode": "type_b_evidence",
        "prop_object": "atmospheric probe",
        "next_episode_hook": "Next, check if a compass works on the Moon.",
        "topic": "Where Would a Probe Land on Jupiter?",
        "brief_context": "NASA Galileo/Juno Jupiter facts: no solid crust to land on; gas compresses smoothly into supercritical fluid and liquid metallic hydrogen under crushing pressure.",
    },
    {
        "id": "spacelab_a4_moon_compass",
        "niche": "dufkon_space_lab",
        "story_mode": "type_a_predict",
        "prop_object": "magnetic compass",
        "next_episode_hook": "Next, see why a Mars sunset turns blue.",
        "topic": "Would a Compass Work on the Moon?",
        "brief_context": "NASA Moon facts: distinguish the Moon's lack of a global dipole magnetic field from localized crustal magnetic anomalies that deflect a needle unpredictably.",
    },
    {
        "id": "spacelab_b4_mars_blue_sunset",
        "niche": "dufkon_space_lab",
        "story_mode": "type_b_evidence",
        "prop_object": "camera sensor",
        "next_episode_hook": "Next, test which world gives you the longest jump.",
        "topic": "Why Does a Sunset Look Blue on Mars?",
        "brief_context": "NASA Curiosity/Perseverance sunset photos: fine Martian dust forward-scatters blue light near the Sun while scattering red light across the rest of the sky.",
    },
    {
        "id": "spacelab_a5_longer_jump_world",
        "niche": "dufkon_space_lab",
        "story_mode": "type_a_predict",
        "prop_object": "measuring tape",
        "next_episode_hook": "Next, watch what a pressure gauge reads on Venus.",
        "topic": "Which World Gives You a Longer Jump?",
        "brief_context": "NASA Moon vs. Mars vs. Earth gravity: explicitly state the assumption of equal takeoff velocity (Moon ~0.165g gives ~6x Earth height, Mars ~0.38g gives ~2.6x).",
    },
    {
        "id": "spacelab_b5_venus_pressure_gauge",
        "niche": "dufkon_space_lab",
        "story_mode": "type_b_evidence",
        "prop_object": "pressure gauge",
        "next_episode_hook": "Next, check if your weight changes on Mars.",
        "topic": "What Does a Pressure Gauge Read on Venus?",
        "brief_context": "NASA Venus facts: show two pressure gauges on the exact same scale (~93x Earth sea-level pressure, ~1,350 psi / ~9.3 MPa, equivalent to 900m underwater).",
    },
    {
        "id": "spacelab_a6_mars_weight",
        "niche": "dufkon_space_lab",
        "story_mode": "type_a_predict",
        "prop_object": "bathroom scale",
        "next_episode_hook": "Next, see what left these tracks untouched on the Moon.",
        "topic": "Would Your Weight Change on Mars?",
        "brief_context": "NASA Mars facts: distinguish weight (drops to ~38% due to 0.38g surface gravity, e.g. 150 lbs -> 57 lbs) from invariant body mass.",
    },
    {
        "id": "spacelab_b6_moon_tracks",
        "niche": "dufkon_space_lab",
        "story_mode": "type_b_evidence",
        "prop_object": "boot print and rover wheel",
        "next_episode_hook": "Follow for more Space Lab tests across the solar system.",
        "topic": "What Left These Tracks on the Moon?",
        "brief_context": "NASA LRO Apollo imagery: real lunar rover wheel and boot tracks remain sharp for millions of years with no wind/rain, eroded only slowly by micrometeorites.",
    },
]

CURATED_TOPIC_QUEUE = [
    *DUFKON_SPACE_LAB_QUEUE,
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
    # --- PILLAR 1 & 2 EXPANSION (Dec 2026 Queue) ---
    {
        "id": "hist_13_augustus_prima_porta",
        "niche": "ancient_history_mythology",
        "topic": "What Roman Emperor Augustus REALLY Looked Like Behind His Ageless Marble Propaganda Statues",
    },
    {
        "id": "sci_31_iss_hull_breach",
        "niche": "extreme_science",
        "topic": "What Actually Happens Physics-Wise If A 1-Meter Hull Breach Opened On The International Space Station?",
    },
    {
        "id": "hist_14_terracotta_army_colors",
        "niche": "ancient_history_mythology",
        "topic": "The Terracotta Army Was Never Gray: Original Lacquer Pigments & Unique Faces Of Qin Shi Huang's Soldiers",
    },
    {
        "id": "sci_32_betelgeuse_supernova",
        "niche": "extreme_science",
        "topic": "What Would Earth's Sky Look Like The Night Betelgeuse Explodes Into A Type II Supernova?",
    },
    {
        "id": "hist_15_otzi_iceman_forensic",
        "niche": "ancient_history_mythology",
        "topic": "Otzi The 5,300-Year-Old Iceman: Forensic Facial Reconstruction, 61 Tattoos & His Final Alpine Ambush",
    },
    {
        "id": "sci_33_deep_submersible_implosion",
        "niche": "extreme_science",
        "topic": "What Happens In 2 Milliseconds During A Deep-Ocean Submersible Implosion At 3,800 Meters?",
    },
    {
        "id": "hist_16_viking_birka_warrior",
        "niche": "ancient_history_mythology",
        "topic": "What Viking Warriors Actually Looked Like: Forensic Bone & DNA Proof From Sweden's Birka Grave",
    },
    {
        "id": "sci_34_io_volcanic_lava_tides",
        "niche": "extreme_science",
        "topic": "Standing On Jupiter's Moon Io: 1,600-Degree Silicate Lava Fountains & 100-Meter Solid Rock Tides",
    },
    {
        "id": "hist_17_cyrus_great_pasargadae",
        "niche": "ancient_history_mythology",
        "topic": "What Cyrus The Great Really Looked Like: Reconstructing Persia's Founder From Pasargadae Reliefs",
    },
    {
        "id": "sci_35_kessler_syndrome_cascade",
        "niche": "extreme_science",
        "topic": "What Happens In 90 Minutes If Kessler Syndrome Triggers A Runaway Orbital Shrapnel Cascade Around Earth?",
    },
    {
        "id": "hist_18_pompeii_casts_ct_scan",
        "niche": "ancient_history_mythology",
        "topic": "Inside Pompeii's Plaster Body Casts: What Modern CT Scans & DNA Revealed About Their Real Faces",
    },
    {
        "id": "sci_36_diamond_rain_neptune",
        "niche": "extreme_science",
        "topic": "Diving 7,000 Kilometers Inside Neptune Where 600-GPa Pressure Squeezes Methane Into Diamond Rain",
    },
]


def count_booked_future_days(tz_offset: str = "+07:00") -> tuple[int, datetime | None]:
    """Return (count of future booked slots, latest scheduled datetime) across local receipts and live YouTube."""
    tz = parse_tz_offset(tz_offset)
    taken_minutes = collect_taken_slots(JOBS_DIR, include_live_youtube=True)
    if not taken_minutes:
        return 0, None
    booked_dts = sorted(datetime.fromtimestamp(m * 60, tz=timezone.utc).astimezone(tz) for m in taken_minutes)
    return len(booked_dts), booked_dts[-1]


def count_unbooked_slots_until(
    until_date_str: str,
    daily_slots: list[str],
    tz_offset: str = "+07:00",
    min_hours_ahead: int = 2,
) -> tuple[int, list[str]]:
    """Count and list every unbooked daily slot from now + min_hours_ahead through until_date_str (YYYY-MM-DD)."""
    tz = parse_tz_offset(tz_offset)
    now = datetime.now(tz)
    earliest = now + timedelta(hours=min_hours_ahead)
    end_dt = datetime.strptime(until_date_str, "%Y-%m-%d").replace(
        tzinfo=tz, hour=23, minute=59, second=59, microsecond=0
    )
    taken = collect_taken_slots(JOBS_DIR, include_live_youtube=True)

    missing_slots: list[str] = []
    day = now.replace(hour=0, minute=0, second=0, microsecond=0)
    while day <= end_dt:
        for hm in sorted(daily_slots):
            hh, mm = hm.split(":")
            candidate = day.replace(hour=int(hh), minute=int(mm), second=0, microsecond=0)
            cand_min = int(candidate.astimezone(timezone.utc).timestamp()) // 60
            if earliest <= candidate <= end_dt and cand_min not in taken:
                missing_slots.append(candidate.isoformat())
        day += timedelta(days=1)
    return len(missing_slots), missing_slots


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
    """Route all new episodes to dufkon_space_lab by default (Option B Soft Transition)."""
    if preferred_niche in ("dufkon_space_lab", "extreme_science", "ancient_history_mythology"):
        return preferred_niche
    return "dufkon_space_lab"


def _lookup_curated_meta(job_id: str) -> dict[str, Any]:
    """Return optional Space Lab metadata (story_mode, prop_object, etc.) for a curated job ID."""
    for item in CURATED_TOPIC_QUEUE:
        if item["id"] == job_id:
            return item
    return {}


def discover_next_topic(preferred_niche: str = "auto", skip_rendered: bool = False) -> tuple[str, str, str]:
    """Find any unscheduled existing job first (zero orphan guarantee), then next non-duplicate Space Lab topic."""
    # 1. Zero-orphan priority: check if any existing job folder lacks a valid upload_receipt.json
    for job_path in sorted(JOBS_DIR.glob("*/job.json")):
        job_dir = job_path.parent
        if not has_valid_upload_receipt(job_dir):
            if skip_rendered and (OUTPUT_DIR / f"{job_dir.name}_shorts.mp4").exists():
                continue
            try:
                job_data = json.loads(job_path.read_text(encoding="utf-8"))
                if job_data.get("hold_for_manual_review"):
                    continue
                topic_title = str(job_data.get("title") or job_dir.name)
                job_niche = str(job_data.get("niche") or "dufkon_space_lab")
            except Exception:
                topic_title = job_dir.name
                job_niche = "ancient_history_mythology" if job_dir.name.startswith("hist_") else "dufkon_space_lab"
            print(f"🔎 [Zero-Orphan Recovery] Found existing unscheduled job '{job_dir.name}' ({job_niche}). Scheduling it first!")
            return job_dir.name, topic_title, job_niche

    target_niche = _choose_next_pillar(preferred_niche)
    uploaded_job_ids = {
        p.name
        for p in JOBS_DIR.iterdir()
        if p.is_dir()
        and (
            has_valid_upload_receipt(p)
            or (skip_rendered and (p / "job.json").exists() and (OUTPUT_DIR / f"{p.name}_shorts.mp4").exists())
        )
    }
    ledger_path = REPO_ROOT / "PRODUCTION_LEDGER.json"

    # 2. Search curated queue matching target_niche, skipping any semantic duplicates
    for item in CURATED_TOPIC_QUEUE:
        if item["id"] in uploaded_job_ids or item.get("niche", "dufkon_space_lab") != target_niche:
            continue
        dup_reason = find_semantic_duplicate_topic(item["id"], item["topic"], JOBS_DIR, ledger_path)
        if dup_reason:
            print(f"⏭️ [Semantic Dedup Skip] {item['id']} matches '{dup_reason}'.")
            continue
        return item["id"], item["topic"], target_niche

    if preferred_niche == "auto":
        for item in CURATED_TOPIC_QUEUE:
            if item["id"] in uploaded_job_ids:
                continue
            dup_reason = find_semantic_duplicate_topic(item["id"], item["topic"], JOBS_DIR, ledger_path)
            if dup_reason:
                print(f"⏭️ [Semantic Dedup Skip] {item['id']} matches '{dup_reason}'.")
                continue
            return item["id"], item["topic"], item.get("niche", "dufkon_space_lab")

    # 3. Fallback to dynamic Gemini generation if curated list for target_niche is exhausted
    print(f"[Producer] Curated topics for '{target_niche}' exhausted. Generating fresh non-duplicate topic...")
    existing_titles: list[str] = []
    for jp in sorted(JOBS_DIR.glob("*/job.json")):
        try:
            existing_titles.append(str(json.loads(jp.read_text(encoding="utf-8")).get("title", jp.parent.name)))
        except Exception:
            existing_titles.append(jp.parent.name)
    avoid_block = "; ".join(existing_titles)

    topic_text = ""
    try:
        from google import genai

        api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
        if api_key:
            client = genai.Client(api_key=api_key)
            if target_niche == "dufkon_space_lab":
                prompt_text = (
                    "Suggest ONE fresh Dufkon Space Lab YouTube Shorts question (<= 65 characters, no hashtags). "
                    "Test an ordinary everyday object (flashlight, thermometer, magnet, balloon, candle, stopwatch) "
                    "on an extraterrestrial world with a visually or audibly verifiable NASA outcome. "
                    f"Must NOT overlap semantically with existing titles: [{avoid_block}]. "
                    "Output ONLY the single complete English question."
                )
            elif target_niche == "ancient_history_mythology":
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
            candidate_text = sanitize_short_title(resp.output_text.strip().strip('"').strip("'"))
            if candidate_text and not find_semantic_duplicate_topic("dynamic_candidate", candidate_text, JOBS_DIR, ledger_path):
                topic_text = candidate_text
    except Exception as exc:
        print(f"[Warn] Dynamic topic generation fallback: {exc}")

    if not topic_text:
        if target_niche == "dufkon_space_lab":
            dynamic_pool = [
                "Would a Candle Burn Inside a Space Station?",
                "How Long Would a Battery Last on Pluto?",
                "Could a Paper Airplane Glide on Mars?",
                "What Would a Thermometer Read on Mercury?",
            ]
        elif target_niche == "ancient_history_mythology":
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
        for idx_offset in range(len(dynamic_pool)):
            candidate = dynamic_pool[(len(uploaded_job_ids) + idx_offset) % len(dynamic_pool)]
            if not find_semantic_duplicate_topic("dynamic_fallback", candidate, JOBS_DIR, ledger_path):
                topic_text = candidate
                break
        if not topic_text:
            topic_text = dynamic_pool[len(uploaded_job_ids) % len(dynamic_pool)]

    prefix = "spacelab" if target_niche == "dufkon_space_lab" else ("hist" if target_niche == "ancient_history_mythology" else "batch")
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
    render_only: bool = False,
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
        meta = _lookup_curated_meta(job_id)
        print(f"[Step 1/5] Generating job spec with Gemini Free Tier (niche={niche})...")
        generate_short_job(
            topic=topic,
            job_id=job_id,
            language="en",
            niche=niche,
            story_mode=str(meta.get("story_mode", "auto")),
            prop_object=str(meta.get("prop_object", "")),
            next_episode_hook=str(meta.get("next_episode_hook", "")),
            brief_context=str(meta.get("brief_context", "")),
        )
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
        print(f"[Step 4/5] Assembling 1080x1920 Short (Shorts Safe-Zone Framing + Fullscreen Evidence)...")
        final_mp4 = assemble_short(job_path, bgm_path=bgm_path)
    else:
        print(f"[Step 4/5] Master Short video already rendered: {final_mp4}")

    if render_only:
        qc_post = evaluate_job_spec(job_dir, video_path=final_mp4)
        (job_dir / "qc_report.json").write_text(json.dumps(qc_post, indent=2, ensure_ascii=False), encoding="utf-8")
        if qc_post["decision"] != "PASS":
            raise RuntimeError(f"Post-render QC failed {job_id} ({qc_post['decision']}, score={qc_post['score']}): {qc_post['reasons']}")
        print(f"🧪 [Render-Only] QC PASS ({qc_post['score']}/100): {final_mp4}")
        return f"RENDERED:{job_id}"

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


def _extract_error_text(exc: Exception | None) -> str:
    if exc is None:
        return ""
    content = getattr(exc, "content", b"")
    content_text = content.decode("utf-8", errors="ignore") if isinstance(content, (bytes, bytearray)) else str(content)
    return f"{exc}\n{content_text}"


def _set_upload_cooldown(exc: Exception | None = None, hours: int = 12) -> None:
    """Defer YouTube uploads until Pacific Midnight reset (08:05 UTC / 15:05 +07:00) for quotaExceeded, or +6h for uploadLimitExceeded."""
    now_utc = datetime.now(timezone.utc)
    err_text = _extract_error_text(exc)
    if "uploadLimitExceeded" in err_text:
        reason = "uploadLimitExceeded"
        retry_after = now_utc + timedelta(hours=6)
    elif "quotaExceeded" in err_text or exc is None:
        reason = "quotaExceeded" if "quotaExceeded" in err_text else "uploadLimitExceeded"
        today_reset = now_utc.replace(hour=8, minute=5, second=0, microsecond=0)
        retry_after = today_reset if now_utc < today_reset else (today_reset + timedelta(days=1))
    else:
        reason = "uploadLimitExceeded"
        retry_after = now_utc + timedelta(hours=hours)
    try:
        UPLOAD_COOLDOWN_PATH.parent.mkdir(parents=True, exist_ok=True)
        UPLOAD_COOLDOWN_PATH.write_text(
            json.dumps({"retry_after": retry_after.isoformat(), "reason": reason}, indent=2),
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
        err_text = _extract_error_text(exc)
        if status in (400, 403) and ("uploadLimitExceeded" in err_text or "quotaExceeded" in err_text):
            return True
    return False


def sweep_unscheduled_ready_outputs(
    dry_run: bool = False,
    min_delay: int = 120,
    limit: int = 2,
    worker_id: str | None = None,
) -> tuple[int, bool]:
    """Immediately upload & schedule any already-rendered Short MP4 that passes QC and lacks a receipt.

    Returns (scheduled_count, hit_daily_limit).
    """
    scheduled = 0
    owner = worker_id or f"sweep_{os.getpid()}"
    for job_path in sorted(JOBS_DIR.glob("*/job.json")):
        if scheduled >= limit:
            break
        job_dir = job_path.parent
        if has_valid_upload_receipt(job_dir):
            continue
        try:
            if json.loads(job_path.read_text(encoding="utf-8")).get("hold_for_manual_review"):
                continue
        except Exception:
            pass
        final_mp4 = OUTPUT_DIR / f"{job_dir.name}_shorts.mp4"
        if final_mp4.exists():
            if not acquire_job_lease(job_dir.name, stage="produce", owner=owner, ttl_seconds=1800):
                log_daemon(f"🔒 [Sweep Lease Busy] Skipping {job_dir.name}: active lease held by another worker.")
                continue
            try:
                qc_res = evaluate_job_spec(job_dir, video_path=final_mp4)
                if qc_res["decision"] != "PASS":
                    print(f"⛔ [QC Sweep Skip] {job_dir.name}: {qc_res['decision']} ({qc_res['score']}/100) - {qc_res['reasons']}")
                    release_job_lease(job_dir.name, stage="produce", owner=owner, last_error="QC did not pass")
                    continue
                print(f"⚡ [Zero-Orphan Sweep] Found rendered MP4 without YouTube schedule: {final_mp4.name}")
                receipt = schedule_and_upload_immediately(job_path=job_path, final_mp4=final_mp4, dry_run=dry_run)
                if receipt and receipt.get("video_id"):
                    if not dry_run:
                        cleanup_job_intermediates(job_dir)
                    scheduled += 1
                    release_job_lease(job_dir.name, stage="produce", owner=owner)
                    if not dry_run and scheduled < limit:
                        time.sleep(min_delay)
                else:
                    release_job_lease(job_dir.name, stage="produce", owner=owner)
            except (YouTubeUploadLimitError, HttpError) as exc:
                if _is_upload_limit_error(exc):
                    release_job_lease(job_dir.name, stage="produce", owner=owner, last_error="YouTube daily upload limit reached")
                    log_daemon(f"⏸️ [YouTube Daily Limit] Sweep paused until next window (pending MP4 kept): {exc}")
                    _set_upload_cooldown(exc=exc)
                    return scheduled, True
                release_job_lease(job_dir.name, stage="produce", owner=owner, last_error=str(exc))
                raise
            except Exception as exc:
                release_job_lease(job_dir.name, stage="produce", owner=owner, last_error=str(exc))
                raise
    return scheduled, False


def _count_ready_unscheduled_outputs() -> int:
    """Count existing unscheduled job folders that already have a rendered MP4 on disk."""
    count = 0
    for job_path in JOBS_DIR.glob("*/job.json"):
        job_dir = job_path.parent
        if has_valid_upload_receipt(job_dir):
            continue
        if (OUTPUT_DIR / f"{job_dir.name}_shorts.mp4").exists():
            count += 1
    return count


def run_producer_cycle(
    target_buffer_days: int = 7,
    batch_limit: int = 2,
    dry_run: bool = False,
    bgm_path: Path | None = None,
    preferred_niche: str = "auto",
    force_produce: int = 0,
    target_until_date: str | None = None,
    render_only: bool = False,
) -> int:
    """Sweep any unscheduled outputs first, then produce & immediately schedule new Shorts until buffer is full."""
    policy = load_policy()
    sched = policy.get("schedule_defaults", {})
    tz_offset = sched.get("timezone_offset", "+07:00")
    daily_slots = list(sched.get("daily_slots", ["19:00"]))
    min_hours_ahead = int(sched.get("min_hours_ahead", 2))
    slots_per_day = max(1, len(daily_slots))
    target_slots = target_buffer_days * slots_per_day
    limits = policy.get("rate_limits", {})
    min_delay = int(limits.get("min_delay_seconds_between_uploads", 120))
    worker_id = f"producer_{os.getpid()}"

    if not dry_run and not render_only:
        cooldown_until = _get_upload_cooldown_until()
        if cooldown_until is not None:
            log_daemon(
                f"⏸️ [YouTube Daily Limit Cooldown] Skipping uploads until {cooldown_until.astimezone(parse_tz_offset(tz_offset)).isoformat()}."
            )
            sync_production_ledger()
            return 0

    swept = 0
    if not render_only:
        # Always sweep any rendered-but-unscheduled MP4 first (capped by batch_limit)
        swept, hit_limit = sweep_unscheduled_ready_outputs(
            dry_run=dry_run,
            min_delay=min_delay,
            limit=batch_limit,
            worker_id=worker_id,
        )
        if hit_limit:
            sync_production_ledger()
            return swept

    booked_count, latest_dt = count_booked_future_days(tz_offset)
    if target_until_date:
        missing_count, missing_slots = count_unbooked_slots_until(
            until_date_str=target_until_date,
            daily_slots=daily_slots,
            tz_offset=tz_offset,
            min_hours_ahead=min_hours_ahead,
        )
        log_daemon(
            f"📊 [STATUS] Current Buffer: {booked_count} scheduled Shorts | Target Date: {target_until_date} | "
            f"Unbooked slots through {target_until_date}: {missing_count} "
            f"(Latest: {latest_dt.isoformat() if latest_dt else 'None'})."
        )
        deficit = max(missing_count, force_produce)
    else:
        log_daemon(
            f"📊 [STATUS] Current Buffer: {booked_count}/{target_slots} scheduled Shorts "
            f"({slots_per_day} slots/day: {', '.join(sorted(daily_slots))} | Latest: {latest_dt.isoformat() if latest_dt else 'None'})."
        )
        deficit = max(target_slots - booked_count, force_produce)

    if render_only:
        ready_pending = _count_ready_unscheduled_outputs()
        deficit = max(0, deficit - ready_pending)
        if ready_pending > 0:
            log_daemon(f"📦 [Render-Only] {ready_pending} unscheduled MP4(s) already ready on disk; remaining to pre-render: {deficit}.")

    if deficit <= 0:
        msg_target = f"through {target_until_date}" if target_until_date else f"{booked_count} >= {target_slots} slots / {target_buffer_days} days"
        log_daemon(f"✨ Buffer is fully stocked ({msg_target}). Syncing ledger...")
        sync_production_ledger()
        return swept

    remaining_budget = max(0, batch_limit - swept)
    to_produce = min(deficit, remaining_budget)
    if to_produce == 0:
        sync_production_ledger()
        return swept

    action_label = "Pre-rendering (QC only, no upload)" if render_only else "Producing & immediately scheduling"
    log_daemon(
        f"🚀 {action_label} {to_produce} Short(s) in this cycle "
        f"(niche_mode={preferred_niche}, deficit={deficit})..."
    )

    produced = swept
    errors = 0
    for idx in range(to_produce):
        job_id, topic, niche = discover_next_topic(preferred_niche=preferred_niche, skip_rendered=render_only)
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
                render_only=render_only,
            )
            if vid:
                produced += 1
                if render_only:
                    log_daemon(f"✅ Pre-rendered & QC-verified {job_id} ({niche})")
                else:
                    log_daemon(f"✅ Scheduled {job_id} ({niche}) -> Video ID: {vid}")
                release_job_lease(job_id, stage="produce", owner=worker_id)
                if idx + 1 < to_produce and not dry_run and not render_only:
                    log_daemon(f"⏳ Cooling down for {min_delay}s per YouTube API rate limit...")
                    time.sleep(min_delay)
        except (YouTubeUploadLimitError, HttpError) as exc:
            if _is_upload_limit_error(exc):
                release_job_lease(job_id, stage="produce", owner=worker_id, last_error="YouTube daily upload limit reached")
                log_daemon(f"⏸️ [YouTube Daily Limit] Deferring {job_id} (rendered video kept pending) and stopping uploads for today: {exc}")
                _set_upload_cooldown(exc=exc)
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
    parser.add_argument(
        "--target-until-date",
        type=str,
        default=None,
        help="Optional target inclusive date YYYY-MM-DD (e.g. 2026-12-31) to book every unbooked daily slot through",
    )
    parser.add_argument("--batch-limit", type=int, default=2, help="Max videos to produce per cycle (safe default: 2)")
    parser.add_argument(
        "--niche",
        choices=["auto", "dufkon_space_lab", "extreme_science", "ancient_history_mythology"],
        default="auto",
        help="Content pillar selection ('auto' routes 100% new episodes to dufkon_space_lab per Option B soft transition)",
    )
    parser.add_argument("--force-produce", type=int, default=0, help="Force produce N new Shorts even if buffer is full")
    parser.add_argument("--loop", action="store_true", help="Run indefinitely in a continuous loop")
    parser.add_argument("--interval", type=int, default=3600, help="Seconds between loop checks (default: 3600s)")
    parser.add_argument("--dry-run", action="store_true", help="Dry run without uploading")
    parser.add_argument("--render-only", action="store_true", help="Pre-render and QC-verify Shorts without uploading to YouTube")
    parser.add_argument("--bgm", type=Path, default=None, help="Optional background music file")
    args = parser.parse_args()

    print("🤖 YouTube Shorts Continuous Production Daemon Started (Dual-Pillar Engine).")
    target_desc = f"until {args.target_until_date}" if args.target_until_date else f"{args.target_buffer_days} days"
    print(
        f"🎯 Target Buffer: {target_desc} | Niche Mode: {args.niche} | "
        f"Mode: {'Infinite Loop' if args.loop else 'Single Pass'}"
        f"{' [RENDER-ONLY]' if args.render_only else ''}\n"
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
                target_until_date=args.target_until_date,
                render_only=args.render_only,
            )
        except Exception as err:
            print(f"⚠️ Unexpected error in producer cycle: {err}")

        if not args.loop:
            break

        print(f"\n💤 Sleeping for {args.interval}s until next check...")
        time.sleep(args.interval)


if __name__ == "__main__":
    main()
