#!/usr/bin/env bash
# Pasang semua alat browser anti-detect Zhang dalam sekali jalan (Linux/macOS).
set -e
python3 -m venv .venv
.venv/bin/pip install -U pip
.venv/bin/pip install -r requirements.txt
# Browser-nya diunduh terpisah (besar, tidak disimpan di repo):
.venv/bin/camoucat fetch            # Firefox Camoucat (~1,3 GB)
.venv/bin/patchright install chromium
echo "Selesai. Tes: .venv/bin/python tests/test_semua.py"
