# GalleryCleaner

GalleryCleaner is a local, keyboard-first image review application for cleaning large image collections with minimal clicks, dialogues, and navigation friction.

User documentation: [README.md](README.md).

## Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [Endpoints documented](#endpoints-documented)
- [Setup](#setup)
- [Run](#run)
- [Usage](#usage)
- [Logging](#logging)
- [Configuration](#configuration)
- [Support](#support)
- [Licence](#licence)
- [Author](#author)

## Features

- **Keyboard-first workflow** - navigate and act on images with single-key shortcuts so a large collection can be triaged without leaving the keyboard. It exists to reduce navigation friction during image review. Press `A`/`Left Arrow` and `D`/`Right Arrow` to move between images, `S`/`Down Arrow` to trash the current image, `Ctrl+Q` and `Ctrl+E` to rotate, `Ctrl+R` to refresh, and `Esc` to return to directory selection.
- **Safe file removal** - move the current image to the operating system trash with `send2trash` instead of deleting it permanently. It exists so a mistaken removal can be undone. Press `S`, use the Down Arrow, or click the trash button.
- **Recursive directory review** - review images from nested subdirectories as a single navigation queue. It exists to handle collections organised in folders. Tick "Operate Recursively" on the directory screen before submitting to include nested images.
- **Two rotation modes** - rotate an image 90 degrees clockwise or counter-clockwise either in the preview only or on disk. It exists so a rotation can be previewed before it is made permanent. Tick "Replicate Rotation On File" (on by default) to write the rotation to the file, or clear it to keep the rotation in the preview only.
- **Image preloading** - preload images around the current position in a background thread. It exists to keep navigation responsive in large collections. Preloading runs automatically as images are displayed.
- **File metadata preview** - show the file name without extension, format, size, resolution, creation timestamp, and modification timestamp beneath the image. It exists so the current file can be judged without leaving the viewer.
- **Progress indication** - show the current image index, a progress bar, and a percentage. It exists so the position in the queue is always visible.
- **Cross-platform desktop application** - run on Windows, macOS, and Linux through a CustomTkinter desktop interface.

## Project Structure

```text
GalleryCleaner/
├── .github/
│   └── workflows/
│       └── tests.yml
├── logs/
│   └── .gitkeep
├── resources/
│   ├── images/
│   └── configuration.json
├── scripts/
│   ├── reset-installation.bat
│   ├── reset-installation.sh
│   ├── run.bat
│   ├── run.sh
│   ├── setup.bat
│   └── setup.sh
├── src/
│   ├── main.py
│   └── models/
│       └── __init__.py
├── tests/
│   ├── __init__.py
│   └── test_gallery_cleaner.py
├── .gitignore
├── AGENTS.md
├── LICENSE
├── pytest.ini
├── README-DEV.md
├── README.md
├── requirements-dev.txt
└── requirements.txt
```

- `src/main.py` - the application: configuration loading, the CustomTkinter `App` window, image listing/display, rotation, preloading, trashing, and logging setup.
- `src/models/` - package reserved for data models.
- `scripts/` - setup, run, and reset-installation scripts.
- `tests/` - automated pytest tests.
- `resources/` - runtime resources (configuration and button icons).
- `logs/` - runtime log files.
- `.github/workflows/tests.yml` - GitHub Actions workflow that runs the tests on Ubuntu and Windows.

## Endpoints documented

GalleryCleaner exposes no HTTP endpoints. It is a local desktop application.

## Setup

1. Install Python 3.10 or higher and make it available on `PATH`.
2. Run `scripts\setup.bat` on Windows, or `bash scripts/setup.sh` on Unix-like systems. The script creates a `.venv` virtual environment and installs `requirements.txt` into it. To do it manually, create a virtual environment and run `pip install -r requirements.txt`. To discard a previous installation's per-installation artefacts (`.venv`, and `.env`/`logs/` when present) and start fresh, run `scripts\reset-installation.bat` or `bash scripts/reset-installation.sh` before re-running setup.
3. Keep the project structure intact. The application loads `resources/configuration.json` and the icons in `resources/images/` relative to the project root, and imports its modules from `src/`.
4. Keep `resources/images/` populated so the button icons load. When an icon is missing, the corresponding button falls back to a text label and the application still runs.

## Run

Start GalleryCleaner:

- Windows: `scripts\run.bat`
- Unix-like: `bash scripts/run.sh`

Both scripts check for Python 3.10+, create or reuse `.venv`, install `requirements.txt`, and start `src/main.py`. Add `--debug` to print script progress messages.

## Usage

1. Launch the application.
2. Enter an absolute directory path that contains images.
3. Optionally tick "Operate Recursively" to include images from subdirectories.
4. Submit the path with the Submit button or the Enter key.
5. Navigate the images and move unwanted files to the trash with the keyboard shortcuts or the on-screen buttons.

If no supported images are found, the directory screen displays an error message.

### Keyboard Shortcuts

| Key | Action |
|---|---|
| `A` / `Left Arrow` | Previous image |
| `D` / `Right Arrow` | Next image |
| `S` / `Down Arrow` | Move current image to trash |
| `Ctrl+Q` | Rotate image counter-clockwise |
| `Ctrl+E` | Rotate image clockwise |
| `Ctrl+R` | Refresh current directory |
| `Esc` | Return to directory selection |
| `Enter` | Submit directory path |

### Supported Image Formats

GalleryCleaner recognises the extensions `.jpg`, `.jpeg`, `.png`, `.gif`, `.bmp`, `.tiff`, `.webp`, `.svg`, `.ico`, `.tga`, and `.psd`. Directory listings ignore any file whose name contains `desktop.ini`.

### Error Handling

Before browsing, GalleryCleaner checks that the path exists, that it is a directory, and that it is readable, writable, and executable. Unreadable or unsupported images fail gracefully during loading without terminating the application.

## Logging

- Logs are written to the `logs/` directory as plain text files named with the application start timestamp (`DD-MM-YYYY_HH.MM.SS.log`).
- The application logs startup, image loading, directory refreshes, and runtime errors through Python's standard `logging` module.
- `run.bat` / `run.sh` accept `--debug` to print script progress messages to the terminal.

## Configuration

GalleryCleaner reads `resources/configuration.json`. If the file is missing, unreadable, or invalid JSON, the application falls back to default behaviour.

The current version defines no user-configurable keys.

## Support

- Open an issue on [GitHub](https://github.com/LorenBll/GalleryCleaner/issues) for bug reports, feature requests, or help.

## Licence

- [LICENSE](LICENSE)

## Author

- [LorenBll](https://github.com/LorenBll)
