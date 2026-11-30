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
    page.select_option("#loginRole", code)
    page.fill("#loginPass", pin)
    page.click("#loginSubmit")

SMALL_TARGETS = """() => {
  const nodes = [...document.querySelectorAll('button, input, select, textarea, a[href], [tabindex]:not([tabindex="-1"])')];
  return nodes.filter(el => {
    const s = getComputedStyle(el);
    if (s.display === 'none' || s.visibility === 'hidden' || el.disabled) return false;
    const r = el.getBoundingClientRect();
    return r.width > 0 && r.height > 0 && (r.width < 44 || r.height < 44);
  }).map(el => ({ id: el.id, text: (el.innerText || el.getAttribute('aria-label') || '').trim().slice(0, 30) }));
}"""

api("/api/reset", "POST")

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1440, "height": 900})
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(BASE)
    page.wait_for_timeout(300)
    assert page.locator("#loginRole option").count() == 5
    assert page.locator(".terminal-note, .demo-hint, #notifyBadge").count() == 0

    login(page, "1001", "cualquier-clave")
    page.wait_for_timeout(200)
    assert page.locator("#openingCard").is_visible()
    page.click('[data-step="inc"][data-i="0"]')
    page.click("#openShiftBtn")
    page.wait_for_timeout(250)
    assert page.locator('[data-screen="pos"]').get_attribute("class").find("active") >= 0

    page.click('[data-add="P001"]')
    page.click("#clientSelect")
    page.click('[data-pick="C004"]')
    page.click("#chargeBtn")
    page.click("#splitToggle")
    page.select_option("#splitM1", "tarjeta")
    page.fill("#splitA1", "50")
    page.select_option("#splitM2", "efectivo")
    page.fill("#splitA2", "39.70")
    page.click("#doCharge")
    page.wait_for_selector(".success-ico", timeout=5000)
    page.click("#seeInvoice")
    invoice_no = page.inner_text("#invNumber")
    assert "001-001-01-" in invoice_no
    state = api("/api/state")
    assert any(h["client_id"] == "C004" and h["doc"] == invoice_no for h in state["clientHistory"])
    print("login por rol + apertura + pago combinado + factura + historial: OK")

    page.click("#userMini")
    page.click("#logoutBtn")
    login(page, "1003")
    page.wait_for_timeout(200)
    assert page.locator('[data-screen="cxc"]').get_attribute("class").find("active") >= 0
    assert page.locator('.side-nav [data-go="pos"]').is_hidden()
    page.click("#userMini")
    assert page.locator(".session-actions").is_visible()
    logout_box = page.locator("#logoutBtn").bounding_box()
    assert logout_box and logout_box["width"] > 200
    page.click("#logoutBtn")
    page.wait_for_selector('[data-screen="login"].active', timeout=10000)
    assert page.locator("#loginCard").is_visible()
    print("rol créditos sin POS + cierre de sesión vertical: OK")

    mobile = browser.new_page(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
    mobile.on("pageerror", lambda e: errors.append(str(e)))
    mobile.goto(BASE)
    assert not mobile.evaluate(SMALL_TARGETS)
    login(mobile, "1005")
    mobile.wait_for_timeout(500)
    assert not mobile.evaluate(SMALL_TARGETS)
    assert mobile.locator('[data-screen="dashboard"]').get_attribute("class").find("active") >= 0
    assert mobile.evaluate("document.documentElement.scrollWidth <= innerWidth + 1")
    assert mobile.evaluate("getComputedStyle(document.querySelector('.topbar')).backdropFilter") == "none"
    mobile.click("#menuBtn")
    assert "open" in mobile.locator("#sidebar").get_attribute("class")
    assert mobile.locator("#menuBtn").get_attribute("aria-expanded") == "true"
    assert mobile.locator("#sideCloseBtn").count() == 0
    assert mobile.locator("#menuBtn use").get_attribute("href") == "#i-x"
    mobile.mouse.move(340, 500)
    mobile.wait_for_timeout(250)
    inverse = mobile.evaluate("""() => {
      const sidebar = getComputedStyle(document.querySelector('#sidebar'));
      const menu = getComputedStyle(document.querySelector('#menuBtn'));
      return { sidebarBg: sidebar.backgroundColor, sidebarText: sidebar.color, menuBg: menu.backgroundColor, menuText: menu.color };
    }""")
    assert inverse["sidebarBg"] == "rgb(255, 255, 255)", inverse
    assert inverse["menuBg"] == "rgb(35, 30, 26)", inverse
    mobile.click("#menuBtn")
    assert "open" not in mobile.locator("#sidebar").get_attribute("class")
    assert mobile.locator("#menuBtn use").get_attribute("href") == "#i-menu"
    mobile.click("#menuBtn")
    mobile.click('.side-nav [data-go="clientes"]')
    mobile.wait_for_selector('[data-screen="clientes"].active')
    assert "open" not in mobile.locator("#sidebar").get_attribute("class")
    mobile.click("#menuBtn")
    mobile.keyboard.press("Escape")
    assert "open" not in mobile.locator("#sidebar").get_attribute("class")
    print("rol admin + móvil 390 + menú lateral abre/cierra: OK")

    browser.close()

print("errores:", len(errors))
for err in errors:
    print(err)
