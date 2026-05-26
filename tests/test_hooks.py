"""Tests for all Claude Code hook scripts in .claude/hooks/."""

from __future__ import annotations

import importlib.util
import io
import json
from pathlib import Path
from types import ModuleType

import pytest

HOOKS_DIR = Path(__file__).resolve().parents[1] / ".claude" / "hooks"


def _load(name: str) -> ModuleType:
    spec = importlib.util.spec_from_file_location(
        name.replace("-", "_"),
        HOOKS_DIR / f"{name}.py",
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)  # type: ignore[attr-defined]
    return module


# Load hook modules once at import time (conftest.py has already patched sys.path)
ar = _load("agent-router")
cbw = _load("check-codex-before-write")
pir = _load("post-implementation-review")
sgr = _load("suggest-gemini-research")
cap = _load("check-codex-after-plan")
pta = _load("post-test-analysis")


def _stdin(payload: dict) -> str:  # type: ignore[type-arg]
    return json.dumps(payload)


# ---------------------------------------------------------------------------
# agent-router
# ---------------------------------------------------------------------------


class TestAgentRouterPatterns:
    def test_research_pat_matches_korean(self) -> None:
        assert ar.RESEARCH_PAT.search("리서치 해줘")  # type: ignore[attr-defined]
        assert ar.RESEARCH_PAT.search("API 문서 찾아줘")  # type: ignore[attr-defined]
        assert ar.RESEARCH_PAT.search("비교 분석")  # type: ignore[attr-defined]

    def test_research_pat_matches_english(self) -> None:
        assert ar.RESEARCH_PAT.search("compare A vs B")  # type: ignore[attr-defined]
        assert ar.RESEARCH_PAT.search("find best library for X")  # type: ignore[attr-defined]

    def test_review_pat_matches(self) -> None:
        assert ar.REVIEW_PAT.search("코드 리뷰")  # type: ignore[attr-defined]
        assert ar.REVIEW_PAT.search("refactor this module")  # type: ignore[attr-defined]
        assert ar.REVIEW_PAT.search("코드 검토 부탁")  # type: ignore[attr-defined]

    def test_build_pat_matches(self) -> None:
        assert ar.BUILD_PAT.search("만들어줘")  # type: ignore[attr-defined]
        assert ar.BUILD_PAT.search("implement the feature")  # type: ignore[attr-defined]
        assert ar.BUILD_PAT.search("scaffold new project")  # type: ignore[attr-defined]

    def test_patterns_do_not_match_neutral_prompt(self) -> None:
        neutral = "파일 열어줘"
        assert not ar.RESEARCH_PAT.search(neutral)  # type: ignore[attr-defined]
        assert not ar.REVIEW_PAT.search(neutral)  # type: ignore[attr-defined]
        assert not ar.BUILD_PAT.search(neutral)  # type: ignore[attr-defined]


class TestAgentRouterMain:
    @pytest.fixture(autouse=True)
    def no_log(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setattr(ar, "log_event", lambda e: None)  # type: ignore[attr-defined]

    def test_empty_payload_exits_ok(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setattr("sys.stdin", io.StringIO("{}"))
        with pytest.raises(SystemExit) as exc:
            ar.main()  # type: ignore[attr-defined]
        assert exc.value.code == 0

    def test_research_prompt_suggests_gemini(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        monkeypatch.setattr("sys.stdin", io.StringIO(_stdin({"prompt": "compare A vs B"})))
        with pytest.raises(SystemExit):
            ar.main()  # type: ignore[attr-defined]
        assert "Gemini" in capsys.readouterr().err

    def test_review_prompt_suggests_codex(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        monkeypatch.setattr("sys.stdin", io.StringIO(_stdin({"prompt": "코드 리뷰 해줘"})))
        with pytest.raises(SystemExit):
            ar.main()  # type: ignore[attr-defined]
        assert "Codex" in capsys.readouterr().err

    def test_build_prompt_suggests_general_agent(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        monkeypatch.setattr("sys.stdin", io.StringIO(_stdin({"prompt": "새 기능 implement 해줘"})))
        with pytest.raises(SystemExit):
            ar.main()  # type: ignore[attr-defined]
        assert "general-purpose" in capsys.readouterr().err

    def test_neutral_prompt_emits_no_hint(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        monkeypatch.setattr("sys.stdin", io.StringIO(_stdin({"prompt": "파일 열어줘"})))
        with pytest.raises(SystemExit):
            ar.main()  # type: ignore[attr-defined]
        assert capsys.readouterr().err == ""

    def test_user_message_key_also_used(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        monkeypatch.setattr("sys.stdin", io.StringIO(_stdin({"user_message": "조사해줘"})))
        with pytest.raises(SystemExit):
            ar.main()  # type: ignore[attr-defined]
        assert "Gemini" in capsys.readouterr().err


# ---------------------------------------------------------------------------
# check-codex-before-write
# ---------------------------------------------------------------------------


class TestCheckCodexBeforeWrite:
    @pytest.fixture(autouse=True)
    def no_log(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setattr(cbw, "log_event", lambda e: None)  # type: ignore[attr-defined]

    def test_no_file_path_exits_ok(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setattr("sys.stdin", io.StringIO("{}"))
        with pytest.raises(SystemExit) as exc:
            cbw.main()  # type: ignore[attr-defined]
        assert exc.value.code == 0

    def test_trivial_suffix_exits_ok_without_hint(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        payload = {"tool_input": {"file_path": "README.md"}}
        monkeypatch.setattr("sys.stdin", io.StringIO(_stdin(payload)))
        with pytest.raises(SystemExit):
            cbw.main()  # type: ignore[attr-defined]
        assert capsys.readouterr().err == ""

    def test_nonexistent_small_file_exits_ok_without_hint(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        payload = {"tool_input": {"file_path": "/nonexistent/path/module.py"}}
        monkeypatch.setattr("sys.stdin", io.StringIO(_stdin(payload)))
        with pytest.raises(SystemExit):
            cbw.main()  # type: ignore[attr-defined]
        assert capsys.readouterr().err == ""

    def test_large_file_suggests_codex(
        self,
        tmp_path: Path,
        monkeypatch: pytest.MonkeyPatch,
        capsys: pytest.CaptureFixture[str],
    ) -> None:
        big_file = tmp_path / "big.py"
        big_file.write_text("x = 1\n" * 210, encoding="utf-8")
        payload = {"tool_input": {"file_path": str(big_file)}}
        monkeypatch.setattr("sys.stdin", io.StringIO(_stdin(payload)))
        with pytest.raises(SystemExit):
            cbw.main()  # type: ignore[attr-defined]
        assert "Codex" in capsys.readouterr().err

    def test_src_dir_file_suggests_codex(
        self,
        tmp_path: Path,
        monkeypatch: pytest.MonkeyPatch,
        capsys: pytest.CaptureFixture[str],
    ) -> None:
        src_dir = tmp_path / "src"
        src_dir.mkdir()
        src_file = src_dir / "module.py"
        src_file.write_text("x = 1\n", encoding="utf-8")
        payload = {"tool_input": {"file_path": str(src_file)}}
        monkeypatch.setattr("sys.stdin", io.StringIO(_stdin(payload)))
        with pytest.raises(SystemExit):
            cbw.main()  # type: ignore[attr-defined]
        assert "Codex" in capsys.readouterr().err

    def test_small_file_outside_src_exits_ok_without_hint(
        self,
        tmp_path: Path,
        monkeypatch: pytest.MonkeyPatch,
        capsys: pytest.CaptureFixture[str],
    ) -> None:
        small_file = tmp_path / "utils.py"
        small_file.write_text("x = 1\n" * 5, encoding="utf-8")
        payload = {"tool_input": {"file_path": str(small_file)}}
        monkeypatch.setattr("sys.stdin", io.StringIO(_stdin(payload)))
        with pytest.raises(SystemExit):
            cbw.main()  # type: ignore[attr-defined]
        assert capsys.readouterr().err == ""


# ---------------------------------------------------------------------------
# post-implementation-review
# ---------------------------------------------------------------------------


class TestPostImplementationReview:
    @pytest.fixture(autouse=True)
    def no_log(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setattr(pir, "log_event", lambda e: None)  # type: ignore[attr-defined]

    def test_load_state_returns_empty_when_file_missing(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        monkeypatch.setattr(pir, "STATE_PATH", tmp_path / ".state.json")  # type: ignore[attr-defined]
        assert pir._load_state() == {}  # type: ignore[attr-defined]

    def test_load_state_returns_parsed_json(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        state_file = tmp_path / ".state.json"
        state_file.write_text(json.dumps({"edits_since_review": 5}), encoding="utf-8")
        monkeypatch.setattr(pir, "STATE_PATH", state_file)  # type: ignore[attr-defined]
        assert pir._load_state() == {"edits_since_review": 5}  # type: ignore[attr-defined]

    def test_load_state_returns_empty_on_invalid_json(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        state_file = tmp_path / ".state.json"
        state_file.write_text("{bad}", encoding="utf-8")
        monkeypatch.setattr(pir, "STATE_PATH", state_file)  # type: ignore[attr-defined]
        assert pir._load_state() == {}  # type: ignore[attr-defined]

    def test_main_below_throttle_does_not_emit_hint(
        self,
        tmp_path: Path,
        monkeypatch: pytest.MonkeyPatch,
        capsys: pytest.CaptureFixture[str],
    ) -> None:
        monkeypatch.setattr(pir, "STATE_PATH", tmp_path / ".state.json")  # type: ignore[attr-defined]
        monkeypatch.setattr("sys.stdin", io.StringIO("{}"))
        with pytest.raises(SystemExit):
            pir.main()  # type: ignore[attr-defined]
        assert capsys.readouterr().err == ""

    def test_main_at_throttle_suggests_codex_and_resets_count(
        self,
        tmp_path: Path,
        monkeypatch: pytest.MonkeyPatch,
        capsys: pytest.CaptureFixture[str],
    ) -> None:
        state_file = tmp_path / ".state.json"
        state_file.write_text(json.dumps({"edits_since_review": 9}), encoding="utf-8")
        monkeypatch.setattr(pir, "STATE_PATH", state_file)  # type: ignore[attr-defined]
        monkeypatch.setattr("sys.stdin", io.StringIO("{}"))
        with pytest.raises(SystemExit):
            pir.main()  # type: ignore[attr-defined]
        assert "Codex" in capsys.readouterr().err
        saved = json.loads(state_file.read_text(encoding="utf-8"))
        assert saved["edits_since_review"] == 0

    def test_main_increments_count_when_below_throttle(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        state_file = tmp_path / ".state.json"
        state_file.write_text(json.dumps({"edits_since_review": 3}), encoding="utf-8")
        monkeypatch.setattr(pir, "STATE_PATH", state_file)  # type: ignore[attr-defined]
        monkeypatch.setattr("sys.stdin", io.StringIO("{}"))
        with pytest.raises(SystemExit):
            pir.main()  # type: ignore[attr-defined]
        saved = json.loads(state_file.read_text(encoding="utf-8"))
        assert saved["edits_since_review"] == 4


# ---------------------------------------------------------------------------
# suggest-gemini-research
# ---------------------------------------------------------------------------


class TestSuggestGeminiResearch:
    @pytest.fixture(autouse=True)
    def no_log(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setattr(sgr, "log_event", lambda e: None)  # type: ignore[attr-defined]

    def test_heavy_pat_matches_compare(self) -> None:
        assert sgr.HEAVY_PAT.search("compare React vs Vue")  # type: ignore[attr-defined]

    def test_heavy_pat_matches_vs(self) -> None:
        assert sgr.HEAVY_PAT.search("React vs Vue performance")  # type: ignore[attr-defined]

    def test_heavy_pat_matches_benchmark(self) -> None:
        assert sgr.HEAVY_PAT.search("benchmark these libraries")  # type: ignore[attr-defined]

    def test_heavy_pat_does_not_match_simple_query(self) -> None:
        assert not sgr.HEAVY_PAT.search("파이썬 문법 설명해줘")  # type: ignore[attr-defined]

    def test_main_heavy_query_suggests_gemini(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        payload = {"tool_input": {"query": "compare A vs B for JSON parsing"}}
        monkeypatch.setattr("sys.stdin", io.StringIO(_stdin(payload)))
        with pytest.raises(SystemExit):
            sgr.main()  # type: ignore[attr-defined]
        assert "gemini" in capsys.readouterr().err.lower()

    def test_main_light_query_emits_no_hint(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        payload = {"tool_input": {"query": "python datetime docs"}}
        monkeypatch.setattr("sys.stdin", io.StringIO(_stdin(payload)))
        with pytest.raises(SystemExit):
            sgr.main()  # type: ignore[attr-defined]
        assert capsys.readouterr().err == ""

    def test_main_empty_query_exits_ok(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        monkeypatch.setattr("sys.stdin", io.StringIO("{}"))
        with pytest.raises(SystemExit):
            sgr.main()  # type: ignore[attr-defined]
        assert capsys.readouterr().err == ""


# ---------------------------------------------------------------------------
# check-codex-after-plan
# ---------------------------------------------------------------------------


class TestCheckCodexAfterPlan:
    @pytest.fixture(autouse=True)
    def no_log(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setattr(cap, "log_event", lambda e: None)  # type: ignore[attr-defined]

    def test_main_always_emits_codex_hint(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        monkeypatch.setattr("sys.stdin", io.StringIO("{}"))
        with pytest.raises(SystemExit):
            cap.main()  # type: ignore[attr-defined]
        assert "Codex" in capsys.readouterr().err

    def test_main_with_plan_path_includes_path_in_hint(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        payload = {"plan_file_path": "/tmp/plan.md"}
        monkeypatch.setattr("sys.stdin", io.StringIO(_stdin(payload)))
        with pytest.raises(SystemExit):
            cap.main()  # type: ignore[attr-defined]
        assert "/tmp/plan.md" in capsys.readouterr().err

    def test_main_tool_input_plan_path_also_works(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        payload = {"tool_input": {"plan_file_path": "/tmp/other-plan.md"}}
        monkeypatch.setattr("sys.stdin", io.StringIO(_stdin(payload)))
        with pytest.raises(SystemExit):
            cap.main()  # type: ignore[attr-defined]
        assert "/tmp/other-plan.md" in capsys.readouterr().err


# ---------------------------------------------------------------------------
# post-test-analysis
# ---------------------------------------------------------------------------


class TestPostTestAnalysis:
    @pytest.fixture(autouse=True)
    def no_log(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setattr(pta, "log_event", lambda e: None)  # type: ignore[attr-defined]

    def test_pytest_failure_suggests_codex(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        payload = {
            "tool_input": {"command": "uv run pytest tests/"},
            "tool_response": {"exit_code": 1, "stderr": "FAILED tests/test_foo.py"},
        }
        monkeypatch.setattr("sys.stdin", io.StringIO(_stdin(payload)))
        with pytest.raises(SystemExit):
            pta.main()  # type: ignore[attr-defined]
        assert "Codex" in capsys.readouterr().err

    def test_pytest_success_emits_no_hint(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        payload = {
            "tool_input": {"command": "uv run pytest"},
            "tool_response": {"exit_code": 0, "stderr": ""},
        }
        monkeypatch.setattr("sys.stdin", io.StringIO(_stdin(payload)))
        with pytest.raises(SystemExit):
            pta.main()  # type: ignore[attr-defined]
        assert capsys.readouterr().err == ""

    def test_non_pytest_command_emits_no_hint(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        payload = {
            "tool_input": {"command": "uv run ruff check ."},
            "tool_response": {"exit_code": 1, "stderr": "error"},
        }
        monkeypatch.setattr("sys.stdin", io.StringIO(_stdin(payload)))
        with pytest.raises(SystemExit):
            pta.main()  # type: ignore[attr-defined]
        assert capsys.readouterr().err == ""

    def test_empty_payload_exits_ok(self, monkeypatch: pytest.MonkeyPatch) -> None:
        monkeypatch.setattr("sys.stdin", io.StringIO("{}"))
        with pytest.raises(SystemExit) as exc:
            pta.main()  # type: ignore[attr-defined]
        assert exc.value.code == 0
