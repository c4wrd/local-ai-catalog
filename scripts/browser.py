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
    page.locator("#variants").click()
    assert "57.35 GB" in page.inner_text("#total")
    page.locator("#core").click()
    assert "9.308 GB" in page.inner_text("#total")
    page.goto(base + "catalog/?bundle=openai-community/gpt2")
    page.get_by_text("Restore full tree").click()
    assert "5.632 GB" in page.inner_text("#total")
    page.get_by_text("Use Native Safetensors").click()
    assert "0.551 GB" in page.inner_text("#total")
    page.locator("#clear").click()
    page.locator("#query").fill("openai-community/gpt2")
    page.locator("tbody input").first.check()
    page.locator("#chosen summary").first.click()
    page.locator("#chosen input").first.uncheck()
    page.goto(base + "models/record-1/")
    page.get_by_text("Inspect all 13 paths", exact=False).click()
    assert page.locator(".help details").count() == 13
    page.goto(base + "language/model-examples/")
    assert page.locator("details[id^=probe-]").count() == 100
    page.locator("#probe-16 summary").click()
    assert "AX-007" in page.locator("#probe-16").inner_text()
    page.goto(base + "examples/")
    assert page.locator("details.help pre").count() == 12
    page.goto(base + "exercises/")
    assert page.locator("main a[download]").count() == 52
    page.goto(base + "practicals/calculators/")
    assert page.locator(".experiment dl").count() == 7
    for key, expected in {
        "memory": "1 GiB",
        "sample": "64.39%",
        "training": "32,768",
        "rank": "4,194,304",
        "preference": "0.6444",
        "confusion": "80%",
        "recovery": "2.222 h",
    }.items():
        box = page.locator('[data-experiment="' + key + '"]')
        assert expected in box.inner_text(), (key, box.inner_text())
        field = box.locator("input").first
        field.fill("")
        assert "needs a value" in box.inner_text()
        box.get_by_role("button").click()
        assert expected in box.inner_text()
    page.get_by_label("Simultaneous requests").fill("4")
    assert "Shortfall" in page.locator('[data-experiment="memory"]').inner_text()
    page.get_by_label("Policy · chosen").fill("-9")
    assert "0.69315" in page.locator('[data-experiment="preference"]').inner_text()
    print("Calculator and exercise checks OK")
    page.set_viewport_size({"width": 390, "height": 820})
    for source in sorted(Path("public").rglob("index.html")):
        path = source.relative_to("public").as_posix().removesuffix("index.html")
        page.goto(base + path)
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth"), path
    assert not errors, errors
    print("Browser OK")
    b.close()
