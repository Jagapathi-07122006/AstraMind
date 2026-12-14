"""Deterministic study planning and revision-card helpers."""
from __future__ import annotations
import re
from typing import Any

def _clean_topics(topics: list[str]) -> list[str]:
    if not isinstance(topics, list) or not topics:
        raise ValueError("At least one topic is required")
    cleaned = []
    for topic in topics:
        if not isinstance(topic, str) or not topic.strip():
            raise ValueError("Every topic must be a non-empty string")
        value = topic.strip()
        if value not in cleaned:
            cleaned.append(value)
    return cleaned

def create_study_plan(topics: list[str], available_minutes: int) -> dict[str, Any]:
    topics = _clean_topics(topics)
    if not isinstance(available_minutes, int) or isinstance(available_minutes, bool) or available_minutes < len(topics):
        raise ValueError("Available minutes must be an integer at least equal to the number of topics")
    base, remainder = divmod(available_minutes, len(topics))
    blocks = []
    for index, topic in enumerate(topics):
        duration = base + (1 if index < remainder else 0)
        blocks.append({
            "id": f"block-{index + 1}",
            "topic": topic,
            "duration_minutes": duration,
            "review_action": "Close notes and recall the main ideas, then check gaps.",
        })
    return {"available_minutes": available_minutes, "total_allocated_minutes": sum(b["duration_minutes"] for b in blocks),
            "blocks": blocks, "note": "Equal time allocation is a starting point; adjust for difficulty and learner needs."}

def generate_revision_cards(notes: str, limit: int = 20) -> list[dict[str, str]]:
    if not isinstance(notes, str) or not notes.strip():
        raise ValueError("Notes must not be empty")
    if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 100:
        raise ValueError("Limit must be between 1 and 100")
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", notes) if s.strip()]
    cards = []
    for index, sentence in enumerate(sentences[:limit], start=1):
        words = re.findall(r"[A-Za-z0-9][A-Za-z0-9'-]*", sentence)
        if len(words) < 4:
            continue
        cards.append({"id": f"card-{index}", "prompt": f"What does this note state? ({index})",
                      "answer": sentence, "source_text": sentence})
    return cards

def check_learning_coverage(requested_topics: list[str], planned_topics: list[str]) -> dict[str, Any]:
    requested = _clean_topics(requested_topics)
    planned = _clean_topics(planned_topics) if planned_topics else []
    planned_map = {topic.casefold(): topic for topic in planned}
    covered = [topic for topic in requested if topic.casefold() in planned_map]
    missing = [topic for topic in requested if topic.casefold() not in planned_map]
    return {"requested_topics": requested, "covered_topics": covered, "missing_topics": missing,
            "coverage_ratio": round(len(covered) / len(requested), 3), "complete": not missing}
