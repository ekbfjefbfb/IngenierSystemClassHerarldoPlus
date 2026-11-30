from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROTO = ROOT / "prototipo"


def read(relative):
    return (ROOT / relative).read_text(encoding="utf-8")


def test_eight_screens_are_declared():
    html = read("prototipo/index.html")
    screens = {
        "login", "pos", "clientes", "factura",
        "productos", "cxc", "cierre", "dashboard",
    }
    for screen in screens:
        assert f'data-screen="{screen}"' in html


def test_login_uses_single_role_menu():
    html = read("prototipo/index.html")
    app = read("prototipo/app.js")
    assert 'id="loginRole"' in html
    role_select = html.split('id="loginRole"', 1)[1].split("</select>", 1)[0]
    assert role_select.count("<option value=") == 5
    assert "id=\"loginRoles\"" not in html
    assert "#loginUser" not in app


def test_sidebar_has_one_working_toggle_control():
    html = read("prototipo/index.html")
    app = read("prototipo/app.js")
    assert 'id="menuBtn"' in html
    assert 'id="sideCloseBtn"' not in html
    assert "function setSidebar(open)" in app
    assert "$('#menuBtn').addEventListener('click'" in app
    assert "$('#sideCloseBtn').addEventListener" not in app


def test_menu_button_uses_inverse_style():
    css = read("prototipo/styles.css")
    assert ".menu-btn.icon-btn{" in css
    block = css.split(".menu-btn.icon-btn{", 1)[1].split("}", 1)[0]
    for prop in ("background:var(--ink-deep)", "border:1px solid var(--ink-deep)", "color:#fff"):
        assert prop in block


def test_no_middot_separators():
    html = read("prototipo/index.html")
    app = read("prototipo/app.js")
    assert " · " not in html
    assert " · " not in app


def test_no_decorative_processing_dots():
    html = read("prototipo/index.html")
    app = read("prototipo/app.js")
    assert 'class="dots"' not in app
    assert 'class="pulse-dot"' not in html
    assert 'id="notifyBadge"' not in html
    assert 'class="nav-dot"' not in html
    css = read("prototipo/styles.css")
    for dead_dot in (".branch-dot", ".pulse-dot", ".nav-dot", ".dots{"):
        assert dead_dot not in css


def test_offline_cache_is_versioned():
    sw = read("prototipo/sw.js")
    html = read("prototipo/index.html")
    assert "coagro-shell-v10" in sw
    assert "app.js?v=9" in sw
    assert "app.js?v=9" in html


def test_production_docs_and_health_endpoint_exist():
    assert (PROTO / "MANUAL_USUARIO.md").is_file()
    server = read("prototipo/server.py")
    assert '"/api/health"' in server
    assert '"/health"' in server
