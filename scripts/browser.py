"""Optional Playwright check against the locally served Pages prefix."""

import json
from pathlib import Path
from playwright.sync_api import sync_playwright

base = "http://127.0.0.1:8011/local-ai-catalog/"
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/chromium", args=["--no-sandbox"])
    page = b.new_page()
    page.set_default_timeout(15000)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("response", lambda r: errors.append(r.url) if r.status >= 400 else None)
    page.route(
        "**/*", lambda r: r.continue_() if r.request.url.startswith(base) else r.abort()
    )
    page.goto(base)
    page.locator("#search input").fill("LoRA")
    page.wait_for_selector(".pagefind-ui__result-link")
    page.goto(base + "catalog/?task=text-generation")
    page.wait_for_selector("tbody input")
    print(page.inner_text("#status"))
    page.locator("#suggest").click()
    print(page.inner_text("#total"))
    with page.expect_download() as dl:
        page.locator("#export").click()
    records = json.loads(dl.value.path().read_text())["models"]
    assert 0 < sum(r["bytes"] for r in records) <= 100 * 10**9
    page.locator("#clear").click()
    page.locator("#query").fill("openai-community/gpt2")
    page.locator("tbody input").first.check()
    page.locator("#chosen summary").first.click()
    page.locator("#chosen input").first.uncheck()
    page.goto(base + "models/record-1/")
    page.get_by_text("Inspect all 13 paths", exact=False).click()
    assert page.locator(".help details").count() == 13
    page.goto(base + "examples/")
    assert page.locator("details.help pre").count() == 6
    page.set_viewport_size({"width": 390, "height": 820})
    for source in sorted(Path("public").rglob("index.html")):
        path = source.relative_to("public").as_posix().removesuffix("index.html")
        page.goto(base + path)
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth"), path
    assert not errors, errors
    print("Browser OK")
    b.close()
