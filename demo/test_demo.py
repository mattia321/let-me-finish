"""Optional UI smoke test; run with Python playwright and Chromium installed."""
import json
import os
from pathlib import Path
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from functools import partial
from playwright.sync_api import sync_playwright, expect

def test_demo():
    root = Path(__file__).parent
    handler = partial(SimpleHTTPRequestHandler, directory=str(root))
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with sync_playwright() as p:
                chromium = os.getenv("CHROMIUM_PATH")
                browser = p.chromium.launch(executable_path=chromium, args=["--no-sandbox"])
                page = browser.new_page(viewport={"width": 1280, "height": 900})
                errors = []
                page.on("pageerror", lambda error: errors.append(str(error)))
                page.goto(f"http://127.0.0.1:{server.server_port}/")
                expect(page.locator("#mode")).to_contain_text("Illustrative")
                expect(page.locator("#bundled-summary")).to_be_visible()
                expect(page.locator("#results-state")).to_contain_text("AI-rated")
                expect(page.locator("#bundled-summary")).to_contain_text("no clear advantage")
                page.locator("#play").click()
                expect(page.locator("#play")).to_contain_text("Pause")
                page.locator("#play").click()
                def seek(seconds):
                    page.locator("#seek").evaluate("(el,v)=>{el.value=v;el.dispatchEvent(new Event('input',{bubbles:true}))}", seconds)
                seek(2)
                expect(page.locator("#fixed-status")).to_have_text("Interrupted")
                expect(page.locator("#adaptive-status")).to_have_text("Still listening")
                seek(4.5)
                expect(page.locator("#adaptive-status")).to_have_text("Turn complete")
                expect(page.locator("#fixed-transcript")).not_to_contain_text("ten minutes.")
                expect(page.locator("#adaptive-transcript")).to_contain_text("ten minutes.")
                page.locator("#restart").click()
                expect(page.locator("#fixed-status")).to_have_text("Ready")
                page.locator("#scenario").select_option("ending")
                seek(2.6)
                expect(page.locator("#adaptive-status")).to_have_text("Turn complete")
                expect(page.locator("#fixed-status")).to_have_text("Still listening")
                page.locator("#scenario").select_option("block")
                page.screenshot(path="/tmp/lmf-desktop.png", full_page=True)
                page.set_viewport_size({"width":390,"height":844})
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
                page.screenshot(path="/tmp/lmf-mobile.png",full_page=True)
                # Imports below are deliberately invented test fixtures, not measured results.
                invented = {"title":"Integration fixture","duration":5,"speech":[{"start":0,"end":1,"text":"Test"}],"fixedDecision":1.7,"adaptiveDecision":2,"fixedOutcome":"done","adaptiveOutcome":"done","reply":"Test reply","provenance":"Synthetic test fixture","scores":[{"time":2,"probability":.9}]}
                def upload(selector,payload):
                    page.locator(selector).set_input_files({"name":"test.json","mimeType":"application/json","buffer":json.dumps(payload).encode()})
                upload("#clip-file", invented)
                expect(page.locator("#mode")).to_contain_text("Imported clip")
                seek(2.2)
                expect(page.locator("#score")).to_contain_text("90%")
                upload("#clip-file", {**invented,"duration":-2})
                expect(page.locator("#error")).to_contain_text("Could not load clip")
                result={"split":"held-out","ratingSource":"ai-rated","source":"Synthetic UI test only","series":[{"name":"Timer","points":[{"delay":.7,"rate":.5,"low":.4,"high":.6}]},{"name":"Adaptive","points":[{"delay":.7,"rate":.3,"low":.2,"high":.4}]}],"headline":{"system":"Adaptive","delay":.7,"rate":.3,"detail":"Synthetic UI test only"}}
                upload("#results-file",result)
                expect(page.locator("#headline")).to_have_text("30.0%")
                expect(page.locator("#bundled-summary")).to_be_hidden()
                expect(page.locator("#imported-summary")).to_be_visible()
                expect(page.locator("#headline-label")).to_contain_text("AI-RATED")
                expect(page.locator("#curve")).to_contain_text("Mean delay after a real ending (seconds)")
                expect(page.locator("#headline-detail")).to_contain_text("mean delay")
                expect(page.locator("#curve-table tbody tr")).to_have_count(2)
                upload("#results-file",{**result,"split":"train"})
                expect(page.locator("#results-error")).to_contain_text("Could not load results")
                assert not errors, errors
                browser.close()
        finally:
            server.shutdown()
            thread.join()

if __name__ == "__main__":
    test_demo()
    print("Demo smoke test passed.")
