# zhang-stealth-tools

Satu repo buat semua alat browser anti-detect Zhang, biar pasang ulang cukup sekali jalan.
Isinya daftar paket + script pasang + tes, bukan salinan paketnya (browser-nya GB-an,
diunduh resmi saat install).

| Alat | Versi teruji | Buat apa |
| --- | --- | --- |
| [Camoucat](https://github.com/daijro/camoucat) | 0.5.12 (browser 159.0-beta.48) | Firefox anti-detect, fingerprint dari C++ |
| [BrowserForge](https://github.com/daijro/browserforge) | 2.0.1 | Generate fingerprint perangkat realistis |
| [Patchright](https://github.com/Kaliiiiiiiiii-Vinyzu/patchright) | 1.64.4 | Playwright Chromium yang ditambal anti-detect |
| [Rebrowser](https://github.com/rebrowser/rebrowser-patches) | 1.64.102 | Patch Playwright (Runtime.Enable leak, dll.) |
| [SeleniumBase](https://github.com/seleniumbase/SeleniumBase) | 4.60.3 | Selenium + UC Mode anti-bot |

## Pasang (Linux/macOS, Python 3.10+)

```bash
git clone https://github.com/Lexus14/zhang-stealth-tools.git
cd zhang-stealth-tools
bash install.sh
.venv/bin/python tests/test_semua.py
```

Catatan: `camoucat fetch` mengunduh browser ~1,3 GB; Patchright mengunduh Chromium-nya
sendiri. Rebrowser bisa memakai Chromium Patchright yang sama lewat `executable_path`.
Di jaringan ber-proxy dengan sertifikat khusus, tambahkan `ignore_https_errors=True`
pada context Camoucat.

Dipakai buat scraping/pengujian yang sah saja; multi-akun dan mengakali batas promo
bisa melanggar aturan situs tujuan.
