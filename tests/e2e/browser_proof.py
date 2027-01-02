"""Manual CI browser proof. The default command is an offline manifest check."""
from contextlib import contextmanager
from datetime import timedelta
from hashlib import sha256
from importlib.metadata import distribution
import json
import os
from pathlib import Path
import re
import socket
import ssl
import subprocess
import sys
from time import monotonic
from traceback import extract_tb
from tempfile import mkdtemp
from uuid import UUID

from playwright.sync_api import Error, expect, sync_playwright

ORIGIN = "https://127.0.0.1:8443"
API = "/api/v1/session"
COOKIE = "__Host-arani_session"
BROWSER = "151.0.7922.34"
REVISION = "1234"
ROOT = Path(__file__).resolve().parents[2]
PRIVATE = ROOT / ".arani-local-imp02c"


def manifest():
    package = distribution("playwright")
    assert package.version == "1.62.0"
    data = package.locate_file("playwright/driver/package/browsers.json")
    item = next(item for item in json.loads(data.read_text())["browsers"] if item["name"] == "chromium")
    assert (item["revision"], item["browserVersion"]) == (REVISION, BROWSER)


def guarded_root():
    assert os.environ.get("GITHUB_ACTIONS") == "true"
    assert os.environ.get("ARANI_PROFILE") == "imp02c" and os.getuid() != 0
    proof = Path(os.environ["ARANI_PROOF_ROOT"])
    assert proof == Path(os.environ["RUNNER_TEMP"]) / "arani-browser-proof"
    assert not proof.is_symlink() and proof.stat().st_uid == os.getuid()
    expected = "/".join(os.environ[k] for k in ("GITHUB_RUN_ID", "GITHUB_RUN_ATTEMPT", "GITHUB_SHA"))
    assert (proof / "owner").read_text().strip() == expected
    return proof


def report(proof, line):
    with (proof / "evidence" / "summary.txt").open("a") as file:
        file.write(line + "\n")


def check_leaf():
    leaf = PRIVATE / "localhost.pem"
    expected = sha256(ssl.PEM_cert_to_DER_cert(leaf.read_text())).hexdigest()
    context = ssl.create_default_context(cafile=str(leaf))
    with socket.create_connection(("127.0.0.1", 8443), timeout=5) as wire:
        with context.wrap_socket(wire, server_hostname="127.0.0.1") as peer:
            assert expected == sha256(peer.getpeercert(binary_form=True)).hexdigest()
            cert = peer.getpeercert()
            assert ("IP Address", "127.0.0.1") in cert["subjectAltName"]
            assert 0 < ssl.cert_time_to_seconds(cert["notAfter"]) - ssl.cert_time_to_seconds(cert["notBefore"]) <= 172800
    return leaf, expected


def nss_home(proof, leaf=None):
    directory = Path(mkdtemp(prefix="profile-", dir=proof / "browser-homes"))
    home = directory / "home"
    nss = home / ".local/share/pki/nssdb"
    nss.mkdir(parents=True, mode=0o700)
    assert not (home / ".pki/nssdb").exists()
    database = f"sql:{nss}"
    subprocess.run(["certutil", "-N", "--empty-password", "-d", database], check=True, capture_output=True)
    if leaf:
        subprocess.run(["certutil", "-A", "-d", database, "-n", "Arani proof leaf", "-t", "P,,", "-i", leaf],
                       check=True, capture_output=True)
        exported = subprocess.check_output(["certutil", "-L", "-d", database, "-n", "Arani proof leaf", "-a"],
                                           text=True)
        assert ssl.PEM_cert_to_DER_cert(exported) == ssl.PEM_cert_to_DER_cert(leaf.read_text())
    environment = {
        "HOME": str(home), "XDG_CONFIG_HOME": str(directory / "config"),
        "XDG_CACHE_HOME": str(directory / "cache"), "PATH": os.environ["PATH"],
        "LANG": "C.UTF-8",
    }
    return environment


@contextmanager
def browser_process(driver, environment):
    browser = driver.chromium.launch(
        executable_path=driver.chromium.executable_path, headless=True, chromium_sandbox=True, env=environment,
    )
    try:
        assert browser.version == BROWSER
        cdp = browser.new_browser_cdp_session()
        arguments = cdp.send("Browser.getBrowserCommandLine")["arguments"]
        disabled = {"--no-sandbox", "--disable-setuid-sandbox", "--ignore-certificate-errors",
                    "--allow-insecure-localhost", "--disable-web-security", "--ignore-certificate-errors-spki-list"}
        assert not disabled.intersection(arg.partition("=")[0] for arg in arguments)
        diagnostic = browser.new_page()
        diagnostic.goto("chrome://sandbox", timeout=7000)
        state = diagnostic.locator("body").inner_text()
        assert re.search(r"Seccomp-BPF sandbox\s+Yes", state, re.I)
        namespace = re.search(r"Namespace sandbox\s+Yes", state, re.I) or (
            re.search(r"PID namespaces\s+Yes", state, re.I)
            and re.search(r"Network namespaces\s+Yes", state, re.I)
        )
        assert namespace or re.search(r"SUID sandbox\s+Yes", state, re.I)
        diagnostic.close()
        yield browser
    finally:
        browser.close()


def capability(driver, proof):
    leaf, fingerprint = check_leaf()
    report(proof, f"leaf sha256={fingerprint}; validity and IP SAN verified against the loopback peer")
    with browser_process(driver, nss_home(proof)) as browser:
        page = browser.new_page(ignore_https_errors=False)
        try:
            page.goto(ORIGIN + "/entry", timeout=7000)
        except Error as error:
            assert "ERR_CERT_AUTHORITY_INVALID" in str(error)
        else:
            raise AssertionError("Untrusted navigation unexpectedly passed")
    report(proof, f"sandbox passed: Chromium {BROWSER}, namespace or SUID and Seccomp-BPF active")
    report(proof, "TLS negative passed: fresh browser rejected the untrusted leaf")
    return nss_home(proof, leaf)


def handoff(slot):
    path = PRIVATE / f"{slot}.entry.secret"
    assert not path.is_symlink() and path.stat().st_mode & 0o077 == 0
    return path.read_text().strip()


def cookie_token(context):
    cookie, = [c for c in context.cookies(ORIGIN) if c["name"] == COOKIE]
    return cookie["value"]


def get_context(page):
    response = page.context.request.get(ORIGIN + API, headers={"X-Arani-Client": "browser"})
    assert response.ok and response.headers["cache-control"] == "no-store"
    return response.json()


def actor(page, role):
    expect(page.get_by_role("heading", name=f"Fictional {role}", exact=True)).to_be_visible()


def enter(page, credential, keyboard=False):
    field = page.get_by_label("One-use entry credential")
    field.fill(credential)
    with page.expect_response(lambda r: r.url == ORIGIN + API + "/bootstrap") as result:
        if keyboard:
            field.press("Tab")
            expect(page.get_by_role("button", name="Enter demo")).to_be_focused()
            page.keyboard.press("Enter")
        else:
            page.get_by_role("button", name="Enter demo").click()
    return result.value


def logout(page, keyboard=False):
    button = page.get_by_role("button", name="Sign out")
    with page.expect_response(lambda r: r.url == ORIGIN + API + "/logout") as result:
        if keyboard:
            button.press("Enter")
        else:
            button.click()
    assert result.value.status == 204
    expect(page.get_by_text("Signed out.", exact=True)).to_be_visible()


def switch(page, role, keyboard=False):
    select = page.get_by_label("Switch fictional actor")
    with page.expect_response(lambda r: r.url == ORIGIN + API + "/switch") as result:
        if keyboard:
            options = select.locator("option").all_text_contents()
            index = options.index(f"Fictional {role}")
            select.press("Home")
            for _ in range(index):
                select.press("ArrowDown")
            select.press("Tab")
            expect(page.get_by_role("button", name="Switch actor")).to_be_focused()
            page.keyboard.press("Enter")
        else:
            select.select_option(label=f"Fictional {role}")
            page.get_by_role("button", name="Switch actor").click()
    assert result.value.status == 200
    actor(page, role)
    expect(page.get_by_role("heading", name=f"Fictional {role}", exact=True)).to_be_focused()


def shot(page, proof, label):
    assert not re.search(r"(?i)(?<![0-9a-f])[0-9a-f]{48,}(?![0-9a-f])", page.locator("body").inner_text())
    field = page.locator("#entry-credential")
    if field.count():
        expect(field).to_have_value("")
    page.screenshot(path=proof / "evidence" / f"{label}.png", animations="disabled", caret="hide")


def db():
    import psycopg
    return psycopg.connect(
        host="127.0.0.1", port=55432, dbname="arani_foundation", user="arani_migrator",
        password=(PRIVATE / "migration.secret").read_text().strip(), connect_timeout=2,
    )


def workspace(slot):
    return UUID((PRIVATE / f"{slot}.workspace").read_text().strip())


def absolute_expiry(slot):
    with db() as conn:
        row = conn.execute(
            "SELECT absolute_until FROM arani.session WHERE workspace_id=%s AND revoked_at IS NULL",
            (workspace(slot),),
        ).fetchone()
        assert row
        return row[0]


def committed_switches(slot):
    with db() as conn:
        return conn.execute(
            "SELECT count(*) FROM arani.audit_event WHERE workspace_id=%s AND event_kind='switch'",
            (workspace(slot),),
        ).fetchone()[0]


def expire_session(slot):
    # Same workspace-first lock order as operator writes, against this disposable database only.
    with db() as conn:
        conn.execute("SELECT id FROM arani.workspace WHERE id=%s FOR UPDATE", (workspace(slot),))
        now = conn.execute("SELECT clock_timestamp()").fetchone()[0]
        assert conn.execute(
            "UPDATE arani.session SET created_at=%s,idle_until=%s WHERE workspace_id=%s AND revoked_at IS NULL",
            (now - timedelta(minutes=30), now - timedelta(seconds=1), workspace(slot)),
        ).rowcount == 1


def reset(slot):
    assert slot in {"FX-A", "FX-B"}
    subprocess.run([sys.executable, "-m", "scripts.local.identity", "reset", slot],
                   check=True, capture_output=True)


class Suite:
    def __init__(self, browser, proof):
        self.proof = proof
        self.left = browser.new_context(viewport={"width": 1280, "height": 800}, ignore_https_errors=False)
        self.right = browser.new_context(ignore_https_errors=False)
        self.page = self.left.new_page()

    def run(self):
        for number in range(1, 13):
            name = f"B-{number:02}"
            try:
                getattr(self, f"proof_{number:02}")()
            except Exception as error:
                # Browser exceptions can include action arguments and headers.
                if isinstance(error, AssertionError):
                    frames = extract_tb(error.__traceback__)
                    line = frames[-1].lineno
                    report(self.proof, f"{name} FAIL ({type(error).__name__}, line {line})")
                else:
                    report(self.proof, f"{name} FAIL ({type(error).__name__})")
                for remaining in range(number + 1, 13):
                    report(self.proof, f"B-{remaining:02} BLOCKED (dependent proof failed)")
                return False
            report(self.proof, f"{name} PASS")
        return True

    def proof_01(self):
        page = self.page
        response = page.goto(ORIGIN + "/entry", timeout=7000)
        assert response and response.ok
        expect(page.get_by_role("heading", name="Evaluator entry", exact=True)).to_be_visible()
        expect(page.get_by_text("Fictional demo", exact=True)).to_be_visible()
        assert not self.left.cookies(ORIGIN)
        shot(page, self.proof, "signed-out")
        assert enter(page, "invalid-fictional-proof-entry").status == 401
        error = page.get_by_role("alert")
        expect(error).to_contain_text("entry credential is unavailable")
        expect(error).to_be_focused()
        expect(page.get_by_label("One-use entry credential")).to_have_value("")
        shot(page, self.proof, "invalid-entry")

    def proof_02(self):
        self.entered = enter(self.page, handoff("FX-A"))
        assert self.entered.status == 201
        actor(self.page, "evaluator")
        expect(self.page.get_by_label("One-use entry credential")).to_have_count(0)
        assert len(get_context(self.page)["permitted_switch_targets"]) == 4
        self.page.reload()
        actor(self.page, "evaluator")
        shot(self.page, self.proof, "fictional-workspace")
        consumed = self.right.new_page()
        consumed.goto(ORIGIN + "/entry")
        assert enter(consumed, handoff("FX-A")).status == 401
        consumed.close()

    def proof_03(self):
        cookie, = [c for c in self.left.cookies(ORIGIN) if c["name"] == COOKIE]
        assert (cookie["secure"], cookie["httpOnly"], cookie["sameSite"], cookie["path"], cookie["domain"]) == (
            True, True, "Strict", "/", "127.0.0.1")
        header = self.entered.header_value("set-cookie")
        assert header and not re.search(r";\s*domain\s*=", header, re.I)
        assert self.entered.header_value("cache-control") == "no-store"
        assert self.page.evaluate("document.cookie") == ""
        assert self.page.evaluate("[localStorage.length, sessionStorage.length]") == [0, 0]
        response = self.page.goto(ORIGIN + "/entry")
        assert response
        csp = response.header_value("content-security-policy")
        assert csp and "default-src 'self'" in csp and "frame-ancestors 'none'" in csp
        actor(self.page, "evaluator")

    def proof_04(self):
        self.old = get_context(self.page)
        self.old_cookie = self.left.cookies(ORIGIN)
        self.old_token = cookie_token(self.left)
        self.absolute = absolute_expiry("FX-A")
        for role in ("student", "problem owner", "academic reviewer", "curator"):
            switch(self.page, role)
            assert get_context(self.page)["actor_label"] == f"Fictional {role}"

    def proof_05(self):
        current = get_context(self.page)
        assert cookie_token(self.left) != self.old_token and current["csrf_token"] != self.old["csrf_token"]
        assert absolute_expiry("FX-A") == self.absolute
        with new_context(self.left.browser) as old:
            old.add_cookies(self.old_cookie)
            assert old.request.get(ORIGIN + API, headers={"X-Arani-Client": "browser"}).status == 401

    def proof_06(self):
        self.page.goto(ORIGIN + "/about")
        self.page.goto(ORIGIN + "/entry")
        actor(self.page, "curator")
        logout(self.page)
        self.page.reload()
        expect(self.page.get_by_label("One-use entry credential")).to_be_visible()
        self.page.goto(ORIGIN + "/about")
        self.page.go_back()
        expect(self.page).to_have_url(ORIGIN + "/entry")
        expect(self.page.get_by_label("One-use entry credential")).to_be_visible()
        assert self.page.get_by_role("heading", name="Fictional curator").count() == 0
        assert not [c for c in self.left.cookies(ORIGIN) if c["name"] == COOKIE]

    def proof_07(self):
        reset("FX-A")
        assert enter(self.page, handoff("FX-A")).status == 201
        actor(self.page, "evaluator")
        expire_session("FX-A")
        self.page.reload()
        expect(self.page.get_by_role("status")).to_contain_text("reenter")
        assert self.page.get_by_role("heading", name="Fictional evaluator").count() == 0

    def proof_08(self):
        reset("FX-A")
        assert enter(self.page, handoff("FX-A")).status == 201
        actor(self.page, "evaluator")
        self.other = self.right.new_page()
        self.other.goto(ORIGIN + "/entry")
        assert enter(self.other, handoff("FX-B")).status == 201
        actor(self.other, "evaluator")
        assert get_context(self.page)["actor_id"] != get_context(self.other)["actor_id"]
        assert cookie_token(self.left) != cookie_token(self.right)
        foreign = get_context(self.other)["permitted_switch_targets"][0]["actor_id"]
        csrf = get_context(self.page)["csrf_token"]
        assert self.page.evaluate("""async ([target, csrf]) => (await fetch('/api/v1/session/switch', {
            method: 'POST', headers: {'Content-Type':'application/json', 'X-CSRF-Token':csrf},
            body: JSON.stringify({target_actor_id:target})
        })).status""", [foreign, csrf]) == 404
        switch(self.page, "student")
        actor(self.other, "evaluator")
        logout(self.other)
        actor(self.page, "student")

    def proof_09(self):
        self.shared = self.left.new_page()
        self.shared.goto(ORIGIN + "/entry")
        actor(self.shared, "student")
        stale = get_context(self.shared)
        switch(self.page, "problem owner")
        actor(self.shared, "problem owner")
        candidate = stale["permitted_switch_targets"][0]["actor_id"]
        assert self.shared.evaluate("""async ([target, csrf]) => (await fetch('/api/v1/session/switch', {
            method: 'POST', headers: {'Content-Type':'application/json', 'X-CSRF-Token':csrf},
            body: JSON.stringify({target_actor_id:target})
        })).status""", [candidate, stale["csrf_token"]]) == 403
        actor(self.shared, "problem owner")

    def proof_10(self):
        # Hold a genuine owner snapshot across a real switch in the other tab.
        captured = []
        def hold(route):
            response = route.fetch(timeout=1000)
            assert response.status == 200 and response.json()["actor_kind"] == "owner"
            captured.append((route, response))

        self.shared.route(ORIGIN + API, hold, times=1)
        with self.shared.expect_request(lambda r: r.url == ORIGIN + API and r.method == "GET"):
            self.shared.evaluate("dispatchEvent(new PageTransitionEvent('pageshow'))")
        expect(self.shared.get_by_role("status")).to_contain_text("Checking")
        # A real backend response is recorded by the route handler before we rotate.
        deadline = monotonic() + 1.0
        while not captured and monotonic() < deadline:
            self.shared.wait_for_timeout(20)
        assert captured
        before = committed_switches("FX-A")
        attempts = []
        def count(request):
            if request.url == ORIGIN + API + "/switch" and request.method == "POST":
                attempts.append(1)
        self.left.on("request", count)
        try:
            switch(self.page, "academic reviewer")
            actor(self.shared, "academic reviewer")
            route, response = captured[0]
            try:
                route.fulfill(response=response)
            except Error as error:
                # Chromium may already have aborted the stale intercepted request.
                assert re.search(r"invalid interception|already handled|no resource with given", str(error), re.I)
            # Give the renderer a turn to process the delivered or aborted GET.
            self.shared.evaluate("new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)))")
            actor(self.shared, "academic reviewer")
            assert get_context(self.shared)["actor_kind"] == "academic"
            assert len(attempts) == 1 and committed_switches("FX-A") == before + 1
        finally:
            self.left.remove_listener("request", count)
        logout(self.page)
        expect(self.shared.get_by_label("One-use entry credential")).to_be_visible()
        assert self.shared.get_by_role("heading", name="Fictional academic reviewer").count() == 0

    def proof_11(self):
        reset("FX-A")
        page = self.page
        page.goto(ORIGIN + "/entry")
        expect(page.get_by_role("main")).to_be_visible()
        expect(page.get_by_role("navigation", name="Primary")).to_be_visible()
        page.keyboard.press("Tab")
        skip = page.get_by_role("link", name="Skip to content")
        expect(skip).to_be_focused()
        page.keyboard.press("Enter")
        expect(page.get_by_role("main")).to_be_focused()
        page.keyboard.press("Tab")
        field = page.get_by_label("One-use entry credential")
        expect(field).to_be_focused()
        assert field.evaluate("(node) => node.matches(':focus-visible') && getComputedStyle(node).outlineStyle !== 'none'")
        assert enter(page, "invalid-fictional-proof-entry", keyboard=True).status == 401
        expect(page.get_by_role("alert")).to_be_focused()
        page.keyboard.press("Tab")
        expect(field).to_be_focused()
        assert enter(page, handoff("FX-A"), keyboard=True).status == 201
        actor(page, "evaluator")
        expect(page.get_by_role("heading", name="Fictional evaluator", exact=True)).to_be_focused()
        expect(page.get_by_role("status")).to_contain_text("Evaluator session active")
        page.keyboard.press("Tab")
        expect(page.get_by_label("Switch fictional actor")).to_be_focused()
        switch(page, "student", keyboard=True)
        for _ in range(3):
            page.keyboard.press("Tab")
        expect(page.get_by_role("button", name="Sign out")).to_be_focused()
        logout(page, keyboard=True)
        expect(field).to_be_focused()

    def proof_12(self):
        reset("FX-A")
        page = self.page
        assert enter(page, handoff("FX-A")).status == 201
        actor(page, "evaluator")
        for width in (1280, 320):
            page.set_viewport_size({"width": width, "height": 800})
            page.emulate_media(reduced_motion="reduce")
            assert page.evaluate("matchMedia('(prefers-reduced-motion: reduce)').matches")
            assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
            expect(page.get_by_text("Fictional demo", exact=True)).to_be_visible()
            actor(page, "evaluator")
            assert page.evaluate("document.getAnimations().every(a => a.playState !== 'running')")
        shot(page, self.proof, "narrow")


@contextmanager
def new_context(browser):
    context = browser.new_context(ignore_https_errors=False)
    try:
        yield context
    finally:
        context.close()


def main():
    manifest()
    command = sys.argv[1] if len(sys.argv) == 2 else "manifest"
    if command == "manifest":
        return 0
    with sync_playwright() as driver:
        if command == "executable":
            print(driver.chromium.executable_path)
            return 0
        assert command == "run"
        proof = guarded_root()
        (proof / "browser-homes").mkdir(mode=0o700)
        try:
            environment = capability(driver, proof)
            with browser_process(driver, environment) as browser:
                page = browser.new_page(ignore_https_errors=False)
                response = page.goto(ORIGIN + "/entry", timeout=7000)
                assert response and response.ok
                expect(page.get_by_role("heading", name="Evaluator entry")).to_be_visible()
                page.close()
                report(proof, "TLS positive passed: isolated NSS accepted the served leaf")
                return 0 if Suite(browser, proof).run() else 1
        except Exception as error:
            # Only fixed stage, type and source line are written to evidence.
            line = extract_tb(error.__traceback__)[-1].lineno
            report(proof, f"browser capability FAIL ({type(error).__name__}, line {line}); full suite blocked")
            return 1


if __name__ == "__main__":
    sys.exit(main())
