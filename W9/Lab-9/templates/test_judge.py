"""Lab 9 tests: copy to tests/test_judge.py. Five tests, all offline: the "judge" is a small
function written here, so each test decides the score. No key, no cost.

ADAPT the two results below so they look like answers from YOUR product.
The CampusPulse versions: Lab-9/examples/campuspulse-evals/tests/test_judge.py
"""
from evals.run_golden import passes, score

ITEM = {"question": "a question from your golden set", "expect": "answered",
        "must_cite": ["a-source-id"], "must_mention": ["an exact phrase"]}                 # ADAPT
GOOD = {"status": "answered", "text": "An answer with an exact phrase in it.",
        "cited": ["a-source-id"], "sources": "the text the answer rests on"}                # ADAPT
REFUSED = {"status": "refused", "text": "I can't answer that.", "cited": [], "sources": ""}


def a_judge(points, reason="because"):
    """A fake judge that always gives the same score, and remembers what it was asked."""
    calls = []

    def judge(question, sources, answer):
        calls.append(answer)
        return points, reason
    judge.calls = calls
    return judge


def test_a_good_answer_passes_both_checks():
    assert passes(ITEM, GOOD, judge=a_judge(0.9)) == (True, [])


def test_a_low_judge_score_fails_with_the_reason_in_words():
    ok, why = passes(ITEM, GOOD, judge=a_judge(0.4, "a claim is not in the sources"))
    assert not ok and why == ["judge 0.40: a claim is not in the sources"]


def test_the_judge_is_not_paid_when_a_code_check_already_failed():
    judge = a_judge(1.0)
    wrong = dict(GOOD, cited=[])                                   # right words, no source
    ok, why = passes(ITEM, wrong, judge=judge)
    assert not ok and judge.calls == []


def test_a_refusal_is_checked_by_code_only():
    judge = a_judge(0.0)
    assert passes({"question": "?", "expect": "refused"}, REFUSED, judge=judge) == (True, [])
    assert judge.calls == []


def test_must_match_fails_an_answer_in_the_wrong_shape():
    item = {"expect": "answered", "must_match": r"\d"}             # "the answer must contain a digit"
    assert score(item, dict(GOOD, text="Room 112."))[0]
    assert not score(item, dict(GOOD, text="The seminar room."))[0]
