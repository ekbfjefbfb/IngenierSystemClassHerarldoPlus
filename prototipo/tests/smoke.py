#!/usr/bin/env python3
"""Prueba de humo del prototipo COAGRO. Requiere Playwright y servidor en :8000."""
import json
import urllib.request
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8000"
errors = []

def api(path, method="GET", data=None):
    body = json.dumps(data).encode() if data is not None else None
    req = urllib.request.Request(BASE + path, data=body, method=method, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req) as res:
        return json.load(res)

def login(page, code="1001", pin="1234"):
    page.fill("#loginUser", code)
    page.fill("#loginPass", pin)
    page.click("#loginSubmit")

api("/api/reset", "POST")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1440, "height": 900})
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(BASE)
    page.wait_for_timeout(300)

    login(page, "1001", "9999")
    page.wait_for_timeout(200)
    assert "PIN incorrecto" in page.inner_text("#passError")
    login(page)
    page.click('[data-step="inc"][data-i="0"]')
    page.click("#openShiftBtn")
    page.wait_for_timeout(250)
    assert page.locator('[data-screen="pos"]').get_attribute("class").find("active") >= 0

    page.click('[data-add="P001"]')
    page.click("#chargeBtn")
    page.click("#doCharge")
    page.wait_for_selector(".success-ico", timeout=5000)
    page.click("#seeInvoice")
    assert "001-001-01-" in page.inner_text("#invNumber")
    print("login PIN + apertura + venta + factura: OK")

    page.click("#userMini")
    page.click("#logoutBtn")
    login(page, "1003")
    page.wait_for_timeout(200)
    assert page.locator('[data-screen="cxc"]').get_attribute("class").find("active") >= 0
    assert page.locator('.side-nav [data-go="pos"]').is_hidden()
    print("rol créditos sin acceso a POS: OK")

    mobile = browser.new_page(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
    mobile.on("pageerror", lambda e: errors.append(str(e)))
    mobile.goto(BASE)
    login(mobile, "1005")
    mobile.wait_for_timeout(200)
    assert mobile.locator('[data-screen="dashboard"]').get_attribute("class").find("active") >= 0
    assert mobile.evaluate("document.documentElement.scrollWidth <= innerWidth + 1")
    print("rol admin + móvil 390 sin overflow: OK")

    browser.close()

print("errores:", len(errors))
for err in errors:
    print(err)
