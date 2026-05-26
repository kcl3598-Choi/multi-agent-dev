from __future__ import annotations

import io
import json
from pathlib import Path

import _common  # available via conftest.py sys.path injection
import pytest


def test_read_payload_returns_dict_from_valid_json(monkeypatch: pytest.MonkeyPatch) -> None:
    data = {"tool": "Edit", "path": "src/main.py"}
    monkeypatch.setattr("sys.stdin", io.StringIO(json.dumps(data)))
    assert _common.read_payload() == data


def test_read_payload_returns_empty_dict_when_stdin_empty(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("sys.stdin", io.StringIO(""))
    assert _common.read_payload() == {}


def test_read_payload_returns_empty_dict_when_invalid_json(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr("sys.stdin", io.StringIO("{bad json"))
    assert _common.read_payload() == {}


def test_read_payload_strips_whitespace(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("sys.stdin", io.StringIO('  {"k": 1}  '))
    assert _common.read_payload() == {"k": 1}


def test_emit_hint_writes_to_stderr(capsys: pytest.CaptureFixture[str]) -> None:
    _common.emit_hint("hint message")
    assert "hint message" in capsys.readouterr().err


def test_ok_exits_zero_and_writes_continue_json(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc:
        _common.ok()
    assert exc.value.code == 0
    assert json.loads(capsys.readouterr().out) == {"continue": True}


def test_log_event_writes_timestamped_jsonl(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    log_file = tmp_path / "log.jsonl"
    monkeypatch.setattr(_common, "LOG_PATH", log_file)

    _common.log_event({"hook": "test", "val": 42})

    line = json.loads(log_file.read_text(encoding="utf-8").strip())
    assert line["hook"] == "test"
    assert line["val"] == 42
    assert "ts" in line


def test_log_event_creates_missing_parent_dir(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    log_file = tmp_path / "deep" / "nested" / "log.jsonl"
    monkeypatch.setattr(_common, "LOG_PATH", log_file)
    _common.log_event({"hook": "test"})
    assert log_file.exists()


def test_log_event_appends_multiple_entries(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    log_file = tmp_path / "log.jsonl"
    monkeypatch.setattr(_common, "LOG_PATH", log_file)

    _common.log_event({"n": 1})
    _common.log_event({"n": 2})

    lines = log_file.read_text(encoding="utf-8").strip().split("\n")
    assert len(lines) == 2
    assert json.loads(lines[0])["n"] == 1
    assert json.loads(lines[1])["n"] == 2
