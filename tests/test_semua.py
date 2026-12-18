"""Tes cepat semua alat: fingerprint, Camoucat, Patchright, Rebrowser, SeleniumBase."""
import glob

def tes_browserforge():
    from browserforge.fingerprints import FingerprintGenerator
    fp = FingerprintGenerator().generate()
    print("BrowserForge OK:", fp.navigator.userAgent[:60], "...")

def tes_patchright_dan_rebrowser():
    exe = glob.glob("/home/*/.cache/ms-playwright/chromium_headless_shell-*/"
                    "chrome-headless-shell-linux64/chrome-headless-shell")
    for nama, modul in [("Patchright", "patchright"), ("Rebrowser", "rebrowser_playwright")]:
        sync = __import__(modul + ".sync_api", fromlist=["sync_playwright"]).sync_playwright
        with sync() as p:
            kw = {"headless": True}
            if exe and nama == "Rebrowser":
                kw["executable_path"] = exe[0]
            b = p.chromium.launch(**kw)
            pg = b.new_page(); pg.goto("about:blank")
            print(nama, "OK, webdriver =", pg.evaluate("navigator.webdriver"))
            b.close()

def tes_camoucat():
    from camoucat.sync_api import Camoucat
    with Camoucat(headless=True, i_know_what_im_doing=True) as browser:
        pg = browser.new_page(ignore_https_errors=True)
        pg.goto("https://example.com", timeout=30000)
        print("Camoucat OK:", pg.title(), "| webdriver =",
              pg.evaluate("navigator.webdriver"))

def tes_seleniumbase():
    from seleniumbase import SB
    print("SeleniumBase OK (import). UC Mode: SB(uc=True, headless=True)")

if __name__ == "__main__":
    tes_browserforge(); tes_patchright_dan_rebrowser()
    tes_seleniumbase(); tes_camoucat()
