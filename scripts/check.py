#!/usr/bin/env python3
"""Headless-browser check for a single-file static site.

Usage:
  python3 scripts/check.py [index.html] [--out shots] [--steps scripts/steps.json] [--offline]

What it does:
  1. Opens the page in headless Chromium at desktop (1280x900) and mobile (390x844) widths.
  2. Fails on any console error or uncaught page error.
  3. Runs basic accessibility checks: html[lang], one <h1>, heading order,
     images with alt, buttons/links/inputs with accessible names, duplicate ids.
  4. Saves full-page screenshots, plus one per "shot" step in steps.json.

steps.json is a list of steps, each one of:
  {"click": "css selector"}  {"press": "Tab"}  {"fill": ["selector", "text"]}
  {"wait": 300}  {"shot": "name"}  {"eval": "js expression"}

--mock "substring=file.json" (repeatable) answers any request whose URL contains
substring with that file, so pages that fetch live data can be tested offline.

Needs: pip install playwright && playwright install chromium (or Google Chrome installed).
Exit code 0 = pass, 1 = problems found.
"""
import argparse, json, pathlib, re, shutil, sys

from playwright.sync_api import sync_playwright

A11Y_JS = r"""
() => {
  const issues = [];
  const name = el => (el.getAttribute('aria-label') || el.getAttribute('aria-labelledby') && [...el.getAttribute('aria-labelledby').split(' ')].map(i => document.getElementById(i)?.textContent || '').join(' ') || el.getAttribute('title') || el.textContent || el.value || '').trim();
  const visible = el => !!(el.offsetWidth || el.offsetHeight || el.getClientRects().length);
  if (!document.documentElement.lang) issues.push('html is missing a lang attribute');
  const h1s = [...document.querySelectorAll('h1')].filter(visible);
  if (h1s.length !== 1) issues.push(`expected exactly 1 visible <h1>, found ${h1s.length}`);
  let last = 0;
  [...document.querySelectorAll('h1,h2,h3,h4,h5,h6')].filter(visible).forEach(h => {
    const lvl = +h.tagName[1];
    if (last && lvl > last + 1) issues.push(`heading jumps from h${last} to h${lvl}: "${h.textContent.trim().slice(0, 50)}"`);
    last = lvl;
  });
  document.querySelectorAll('img').forEach(i => { if (!i.hasAttribute('alt')) issues.push(`img without alt: ${i.src.slice(0, 60)}`); });
  document.querySelectorAll('button, a[href], [role=button], [role=tab]').forEach(el => {
    if (visible(el) && !name(el)) issues.push(`control without accessible name: ${el.outerHTML.slice(0, 80)}`);
  });
  document.querySelectorAll('input, select, textarea').forEach(el => {
    if (el.type === 'hidden' || !visible(el)) return;
    const labelled = el.labels?.length || el.getAttribute('aria-label') || el.getAttribute('aria-labelledby');
    if (!labelled) issues.push(`form field without label: ${el.outerHTML.slice(0, 80)}`);
  });
  const ids = {};
  document.querySelectorAll('[id]').forEach(el => { ids[el.id] = (ids[el.id] || 0) + 1; });
  Object.entries(ids).forEach(([id, n]) => { if (n > 1) issues.push(`duplicate id "${id}" x${n}`); });
  return issues;
}
"""


def chrome_path():
    for p in ("google-chrome", "chromium", "chromium-browser"):
        if shutil.which(p):
            return shutil.which(p)
    return None


def run(page_url, out, steps, offline, mocks=()):
    out.mkdir(parents=True, exist_ok=True)
    problems = []
    with sync_playwright() as p:
        kw = {"headless": True}
        try:
            browser = p.chromium.launch(**kw)
        except Exception:
            browser = p.chromium.launch(executable_path=chrome_path(), **kw)
        for label, vp in (("desktop", {"width": 1280, "height": 900}), ("mobile", {"width": 390, "height": 844})):
            ctx = browser.new_context(viewport=vp, reduced_motion="reduce")
            page = ctx.new_page()
            def handle(route):
                for sub, body in mocks:
                    if sub in route.request.url:
                        return route.fulfill(status=200, body=body, content_type="application/json", headers={"Access-Control-Allow-Origin": "*"})
                return route.abort() if offline else route.continue_()
            if offline or mocks:
                page.route(re.compile(r"^https?://"), handle)
            errs = []
            page.on("console", lambda m: errs.append(f"console.{m.type}: {m.text}") if m.type == "error" and "net::ERR" not in m.text and "Failed to load resource" not in m.text else None)
            page.on("pageerror", lambda e: errs.append(f"pageerror: {e}"))
            page.goto(page_url, wait_until="load")
            page.wait_for_timeout(600)
            page.screenshot(path=str(out / f"{label}-home.png"), full_page=True)
            for issue in page.evaluate(A11Y_JS):
                problems.append(f"[{label}] a11y: {issue}")
            for i, step in enumerate(steps):
                try:
                    if "click" in step: page.click(step["click"], timeout=3000)
                    elif "press" in step: page.keyboard.press(step["press"])
                    elif "fill" in step: page.fill(step["fill"][0], step["fill"][1])
                    elif "wait" in step: page.wait_for_timeout(step["wait"])
                    elif "eval" in step: page.evaluate(step["eval"])
                    elif "shot" in step:
                        page.wait_for_timeout(250)
                        page.screenshot(path=str(out / f"{label}-{step['shot']}.png"), full_page=True)
                        for issue in page.evaluate(A11Y_JS):
                            problems.append(f"[{label}/{step['shot']}] a11y: {issue}")
                except Exception as e:
                    problems.append(f"[{label}] step {i} {step} failed: {str(e).splitlines()[0]}")
            problems += [f"[{label}] {e}" for e in errs]
            ctx.close()
        browser.close()
    return sorted(set(problems))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("html", nargs="?", default="index.html")
    ap.add_argument("--out", default="shots")
    ap.add_argument("--steps")
    ap.add_argument("--offline", action="store_true", help="block all network requests")
    ap.add_argument("--mock", action="append", default=[], help="URL_SUBSTRING=path/to/response.json")
    a = ap.parse_args()
    url = pathlib.Path(a.html).resolve().as_uri()
    steps = json.loads(pathlib.Path(a.steps).read_text()) if a.steps else []
    mocks = [(m.rsplit("=", 1)[0], pathlib.Path(m.rsplit("=", 1)[1]).read_text()) for m in a.mock]
    problems = run(url, pathlib.Path(a.out), steps, a.offline, mocks)
    for p in problems:
        print("FAIL", p)
    print(f"{len(problems)} problem(s). Screenshots in {a.out}/")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
