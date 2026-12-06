#!/usr/bin/env bash
set -u

# Delete the artefacts generated during installation, so the next run
# counts as a fresh installation. This does NOT touch source files or
# tracked resources.

cd "$(dirname "$0")/.."

echo
echo "GalleryCleaner - Reset Installation"
echo

echo "Deleting per-installation artefacts..."

if [ -d ".venv" ]; then
  rm -rf ".venv"
  echo "  deleted .venv/"
else
  echo "  .venv not found, skipping"
fi

if [ -f ".env" ]; then
  rm -f ".env"
  echo "  deleted .env"
else
  echo "  .env not found, skipping"
fi

if [ -d "logs" ]; then
  rm -rf "logs"
  echo "  deleted logs/"
else
  echo "  logs not found, skipping"
fi

echo
echo "==============================================="
echo "  Per-installation artefacts removed"
echo "==============================================="
echo
echo "Next: scripts/setup.sh (creates a new installation)"
