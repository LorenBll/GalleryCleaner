"""Tests for GalleryCleaner models and pure utility logic."""

from __future__ import annotations

import json
import os
import sys
import types
from pathlib import Path

import pytest


def _install_gui_mocks() -> None:
    """Mock GUI-heavy modules so src.main can be imported in headless tests."""
    if "customtkinter" not in sys.modules:
        ctk = types.ModuleType("customtkinter")

        class _Dummy:
            def __init__(self, *args, **kwargs):
                pass

            def grid(self, *args, **kwargs):
                pass

            def grid_remove(self, *args, **kwargs):
                pass

            def grid_columnconfigure(self, *args, **kwargs):
                pass

            def grid_rowconfigure(self, *args, **kwargs):
                pass

            def bind(self, *args, **kwargs):
                pass

            def configure(self, *args, **kwargs):
                pass

            def pack(self, *args, **kwargs):
                pass

            def winfo_width(self):
                return 800

            def winfo_height(self):
                return 500

            def winfo_rootx(self):
                return 0

            def winfo_rooty(self):
                return 0

            def winfo_viewable(self):
                return False

            def update_idletasks(self):
                pass

            def bbox(self, *args, **kwargs):
                return (0, 0, 0, 0)

            def focus_set(self):
                pass

            def delete(self, *args, **kwargs):
                pass

            def get(self):
                return False

            def select(self):
                pass

        ctk.CTk = _Dummy
        ctk.CTkFrame = _Dummy
        ctk.CTkEntry = _Dummy
        ctk.CTkCheckBox = _Dummy
        ctk.CTkLabel = _Dummy
        ctk.CTkButton = _Dummy
        ctk.CTkProgressBar = _Dummy
        ctk.CTkImage = _Dummy
        ctk.set_appearance_mode = lambda *a, **k: None
        ctk.set_default_color_theme = lambda *a, **k: None
        sys.modules["customtkinter"] = ctk

    if "send2trash" not in sys.modules:
        m = types.ModuleType("send2trash")
        m.send2trash = lambda *a, **k: None
        sys.modules["send2trash"] = m

    if "PIL" not in sys.modules:
        pil = types.ModuleType("PIL")
        pil_image = types.ModuleType("PIL.Image")

        class _Img:
            width = 100
            height = 100
            mode = "RGB"
            format = "PNG"
            info = {}

            def __enter__(self):
                return self

            def __exit__(self, *args):
                return False

            def rotate(self, *args, **kwargs):
                return self

            def save(self, *args, **kwargs):
                return None

            def convert(self, *args, **kwargs):
                return self

            def transpose(self, *args, **kwargs):
                return self

        class _Transpose:
            FLIP_LEFT_RIGHT = 0

        pil_image.open = lambda *a, **k: _Img()
        pil_image.Transpose = _Transpose
        pil.Image = pil_image
        sys.modules["PIL"] = pil
        sys.modules["PIL.Image"] = pil_image

    # tkinter is usually present, but mock minimal bits if missing.
    if "tkinter" not in sys.modules:
        tk = types.ModuleType("tkinter")
        tk.Event = object
        tk.Toplevel = object
        tk.Label = object
        tk.LEFT = "left"
        tk.SOLID = "solid"
        sys.modules["tkinter"] = tk


_install_gui_mocks()

from models import PostRequest, PostResponse  # noqa: E402
import main  # noqa: E402


def test_post_request_defaults() -> None:
    req = PostRequest(url="http://127.0.0.1:1")
    assert req.url == "http://127.0.0.1:1"
    assert req.body == b""
    assert req.timeout == 30.0
    assert req.headers == {}


def test_post_response_shape() -> None:
    resp = PostResponse(status_code=200, reason="OK", body="{}", body_size=2, headers={}, json_body={})
    assert resp.status_code == 200
    assert resp.json_body == {}


def test_is_image_file_recognises_supported_extensions() -> None:
    app = object.__new__(main.App)
    assert app.is_image_file("photo.JPG") is True
    assert app.is_image_file("icon.png") is True
    assert app.is_image_file("vector.SVG") is True
    assert app.is_image_file("document.txt") is False
    assert app.is_image_file("archive.zip") is False


def test_list_images_non_recursive_filters_and_skips_desktop_ini(tmp_path: Path) -> None:
    (tmp_path / "a.jpg").write_bytes(b"x")
    (tmp_path / "b.png").write_bytes(b"x")
    (tmp_path / "notes.txt").write_text("x", encoding="utf-8")
    (tmp_path / "desktop.ini").write_text("x", encoding="utf-8")
    nested = tmp_path / "nested"
    nested.mkdir()
    (nested / "nested.jpg").write_bytes(b"x")

    app = object.__new__(main.App)
    images = app.list_images(str(tmp_path), recursive=False)
    names = sorted(os.path.basename(p) for p in images)

    assert names == ["a.jpg", "b.png"]


def test_list_images_recursive_includes_nested(tmp_path: Path) -> None:
    (tmp_path / "a.jpg").write_bytes(b"x")
    nested = tmp_path / "nested"
    nested.mkdir()
    (nested / "nested.png").write_bytes(b"x")

    app = object.__new__(main.App)
    images = app.list_images(str(tmp_path), recursive=True)
    names = sorted(os.path.basename(p) for p in images)

    assert names == ["a.jpg", "nested.png"]


def test_load_configuration_defaults_when_missing(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(main, "CONFIG_PATH", tmp_path / "missing.json")
    monkeypatch.setattr(main, "_config_cache", None)
    config = main._load_configuration()
    assert config == {}


def test_load_configuration_reads_json(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    config_path = tmp_path / "configuration.json"
    config_path.write_text(json.dumps({"diskidentifierPort": 12345, "servicehandlerEnabled": False}), encoding="utf-8")
    monkeypatch.setattr(main, "CONFIG_PATH", config_path)
    monkeypatch.setattr(main, "_config_cache", None)
    config = main._load_configuration()
    assert config["diskidentifierPort"] == 12345
    assert config["servicehandlerEnabled"] is False
