"""Shared helpers for the HackerTube pipeline. Standard library only."""
import hashlib
import json
import os
import re
import sqlite3
import tempfile
import unicodedata
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
KB = ROOT / "kb"
DB_PATH = DATA / "pipeline.db"
RAW_VIDEOS = ROOT / "raw_videos.txt"

SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS talks(
  talk_id TEXT PRIMARY KEY, title TEXT, channel TEXT, duration_sec INTEGER, duration_str TEXT,
  source_line_start INTEGER, source_line_end INTEGER, domain TEXT, priority_score REAL,
  tier INTEGER, pilot INTEGER DEFAULT 0, pilot_role TEXT, duplicate_group TEXT,
  primary_rec_id TEXT, slug TEXT, parsed_at TEXT);
CREATE TABLE IF NOT EXISTS recordings(
  rec_id TEXT PRIMARY KEY, talk_id TEXT, title TEXT, channel TEXT, duration_sec INTEGER,
  duration_str TEXT, source_line_start INTEGER, source_line_end INTEGER, inline_url TEXT,
  is_primary INTEGER DEFAULT 0,
  video_id TEXT, url TEXT, identity_status TEXT DEFAULT 'unresolved', match_score REAL,
  candidates_json TEXT, video_title TEXT, video_channel TEXT, video_duration_sec INTEGER,
  caption_source TEXT, caption_lang TEXT, word_count INTEGER, est_tokens INTEGER, sha256 TEXT,
  visual_dependency TEXT, fetch_status TEXT DEFAULT 'pending', fetch_error TEXT, fetched_at TEXT);
CREATE TABLE IF NOT EXISTS extractions(
  talk_id TEXT PRIMARY KEY, schema_type TEXT, tier INTEGER, agent TEXT, model TEXT, job_id TEXT,
  status TEXT, attempts INTEGER DEFAULT 0, qa_status TEXT, updated_at TEXT);
CREATE TABLE IF NOT EXISTS jobs(
  job_id TEXT PRIMARY KEY, kind TEXT, agent TEXT, talk_ids TEXT, est_tokens INTEGER,
  status TEXT, created_at TEXT);
CREATE TABLE IF NOT EXISTS qa_results(
  id INTEGER PRIMARY KEY AUTOINCREMENT, talk_id TEXT, run_at TEXT, passed INTEGER,
  word_count INTEGER, errors TEXT);
CREATE TABLE IF NOT EXISTS agent_runs(
  id INTEGER PRIMARY KEY AUTOINCREMENT, job_id TEXT, agent TEXT, total_tokens INTEGER,
  tool_uses INTEGER, duration_ms INTEGER, recorded_at TEXT);
CREATE TABLE IF NOT EXISTS kv(key TEXT PRIMARY KEY, value TEXT);
CREATE TABLE IF NOT EXISTS quarantine(line_no INTEGER, text TEXT);
"""


def connect() -> sqlite3.Connection:
    DATA.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH, timeout=30)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")
    conn.executescript(SCHEMA_SQL)
    return conn


def atomic_write(path: Path, content: Any) -> None:
    """Write to a temp file in the same directory, then os.replace."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    data = content if isinstance(content, bytes) else str(content).encode("utf-8")
    fd, tmp = tempfile.mkstemp(dir=str(path.parent), prefix="." + path.name + ".", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


def now_utc() -> str:
    import datetime
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha1_hex(text: str, n: int = 10) -> str:
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:n]


def slugify(text: str, max_len: int = 60) -> str:
    norm = unicodedata.normalize("NFKD", text)
    norm = norm.encode("ascii", "ignore").decode("ascii").lower()
    norm = re.sub(r"[^a-z0-9]+", "-", norm).strip("-")
    return (norm[:max_len].strip("-")) or "untitled"


def norm_key(text: str) -> str:
    """Lowercase, accent-free, alphanumeric-only key used for matching."""
    norm = unicodedata.normalize("NFKD", text)
    norm = "".join(c for c in norm if not unicodedata.combining(c)).lower()
    norm = re.sub(r"[^\w]+", " ", norm, flags=re.UNICODE).replace("_", " ")
    return re.sub(r"\s+", " ", norm).strip()


def parse_duration(text: str) -> Optional[int]:
    parts = text.split(":")
    if not 2 <= len(parts) <= 3 or not all(p.isdigit() for p in parts):
        return None
    nums = [int(p) for p in parts]
    if nums[-1] > 59 or (len(nums) == 3 and nums[1] > 59):
        return None
    if len(nums) == 2:
        return nums[0] * 60 + nums[1]
    return nums[0] * 3600 + nums[1] * 60 + nums[2]


def fmt_hms(sec: int) -> str:
    sec = int(sec)
    h, rem = divmod(sec, 3600)
    m, s = divmod(rem, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def fmt_mmss(sec: float) -> str:
    """MM:SS where MM is total minutes (not wrapped at 60), so long talks stay unambiguous."""
    sec = int(sec)
    return f"{sec // 60:02d}:{sec % 60:02d}"


TS_RE = re.compile(r"\[(\d{1,3}):([0-5]\d)\]")


def ts_to_sec(minutes: str, seconds: str) -> int:
    return int(minutes) * 60 + int(seconds)


def estimate_tokens(text: str) -> int:
    return int(len(text) / 3.6) + 1


def read_jsonl(path: Path) -> List[Dict[str, Any]]:
    rows: List[Dict[str, Any]] = []
    if not Path(path).exists():
        return rows
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def talk_paths(talk_id: str, slug: str, tier: int) -> Dict[str, Path]:
    return {
        "card": (KB / "01_talks" if tier in (1, 2) else KB / "01_archive") / f"{talk_id}_{slug}.md",
        "segments": DATA / "segments" / f"{talk_id}.jsonl",
        "transcript": DATA / "transcripts" / f"{talk_id}_{slug}.txt",
        "vtt": DATA / "raw_captions" / f"{talk_id}.vtt",
        "questions_part": KB / "retrieval" / "parts" / f"{talk_id}.questions.jsonl",
        "rubrics_part": KB / "retrieval" / "parts" / f"{talk_id}.rubrics.jsonl",
    }
