import pytest
from astramind.core import create_study_plan, generate_revision_cards, check_learning_coverage

def test_study_plan_allocates_all_minutes():
    plan = create_study_plan(["Math", "Python", "AI"], 100)
    assert plan["total_allocated_minutes"] == 100
    assert sum(x["duration_minutes"] for x in plan["blocks"]) == 100

def test_study_plan_rejects_insufficient_time():
    with pytest.raises(ValueError):
        create_study_plan(["Math", "AI"], 1)

def test_revision_cards_keep_source_text():
    cards = generate_revision_cards("Machine learning uses data to identify patterns. Models are evaluated on unseen examples.")
    assert len(cards) == 2
    assert cards[0]["answer"] == cards[0]["source_text"]

def test_revision_cards_reject_empty_notes():
    with pytest.raises(ValueError):
        generate_revision_cards(" ")

def test_coverage_finds_missing_topics():
    result = check_learning_coverage(["Math", "AI"], ["math"])
    assert result["covered_topics"] == ["Math"]
    assert result["missing_topics"] == ["AI"]
    assert not result["complete"]

def test_duplicate_topics_are_deduplicated():
    plan = create_study_plan(["Math", "Math", "AI"], 60)
    assert len(plan["blocks"]) == 2
