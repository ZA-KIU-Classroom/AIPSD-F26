"""Lab 11 tests: copy to tests/test_seam.py. The seam test from the Week 11 lecture (slide 10), with ADAPT marks.

Only the edge may know who you rent models from. The edge is two files: the table
(src/providers.py) and the adapter (src/llm.py). A model name, a supplier's address or the
supplier's SDK anywhere else in your code fails the build, locally and in CI.

Three ADAPT lines: which files are the edge, which folders hold your code, and the names of
your suppliers. Then run `pytest tests/test_seam.py`. On a Lab 10 repo it is red first: the red
list IS your to-do list for Step 1. All four tests run offline: no key, no network, no cost.

The CampusPulse version, with two more tests: Lab-11/examples/campuspulse-portable/tests/test_seam.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

EDGE = {"src/providers.py", "src/llm.py"}        # ADAPT 1: your table and your adapter, as paths from the repo root
FOLDERS = ["src", "evals"]                       # ADAPT 2: every folder with Python you wrote (app/, api/, bot/ ...)

# ADAPT 3: add your suppliers. Four kinds of leak, one pattern each:
#   an SDK import             from openai import ..., import anthropic, from google import genai
#   a gateway model name      google/gemini-3.8-flash, anthropic/claude-haiku-5.5, meta-llama/...
#   a bare model name         gemini-3.8-flash, claude-haiku-5.5, gpt-oss:20b (a direct path names models this way)
#   a supplier address        openrouter.ai, googleapis.com, localhost:11434
VENDOR = re.compile(
    r"^[ \t]*(?:from|import)[ \t]+(?:openai|anthropic|google\.genai|google\.generativeai|mistralai|groq|ollama)\b.*"
    r"|^[ \t]*from[ \t]+google[ \t]+import[ \t]+genai\b.*"
    r"|\b(?:openai|anthropic|google|meta-llama|mistralai|deepseek|qwen|x-ai)/[\w.:-]+"
    r"|\b(?:gemini|claude|gpt|llama|mistral|qwen|deepseek)-[\w.:-]*\d[\w.:-]*"
    r"|openrouter\.ai|googleapis\.com|api\.openai\.com|api\.anthropic\.com|api\.groq\.com|localhost:11434",
    re.M)


def leaks(root=ROOT):
    """{file: [what it names]} for every file outside the edge that names a supplier or a model."""
    found = {}
    for folder in FOLDERS:
        for file in sorted((root / folder).rglob("*.py")):
            name = file.relative_to(root).as_posix()
            hits = VENDOR.findall(file.read_text(encoding="utf-8"))
            if name not in EDGE and hits:
                found[name] = hits
    return found


def test_only_the_edge_knows_the_vendor():
    assert leaks() == {}


def test_the_seam_test_catches_a_planted_leak(tmp_path):
    """A test that cannot fail proves nothing. The lecture's leak, planted in a copy, must be found."""
    (tmp_path / FOLDERS[0]).mkdir()
    (tmp_path / FOLDERS[0] / "agent.py").write_text('model = "google/gemini-3.8-flash"\n', encoding="utf-8")
    assert leaks(tmp_path) == {f"{FOLDERS[0]}/agent.py": ["google/gemini-3.8-flash"]}


def test_a_borrowed_error_class_is_a_leak_too(tmp_path):
    (tmp_path / FOLDERS[0]).mkdir()
    (tmp_path / FOLDERS[0] / "agent.py").write_text("from openai import RateLimitError\n", encoding="utf-8")
    assert list(leaks(tmp_path)) == [f"{FOLDERS[0]}/agent.py"]


def test_every_path_points_at_a_supplier_in_the_table():
    from src.providers import DEFAULT, PATHS, PROVIDERS
    assert DEFAULT in PATHS
    assert {supplier for supplier, _model in PATHS.values()} <= set(PROVIDERS)
