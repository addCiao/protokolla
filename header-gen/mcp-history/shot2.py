import sys, pathlib
from playwright.sync_api import sync_playwright
n, tag = sys.argv[1], sys.argv[2]
d = pathlib.Path(__file__).parent.resolve()
url = (d / f"mock-{n}-v2.html").as_uri()
edge = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=edge, headless=True)
    for name, w, h in (("pc",1280,1400),("sp",390,1200)):
        pg = b.new_page(viewport={"width":w,"height":h}, device_scale_factor=1)
        pg.goto(url); pg.wait_for_load_state("load")
        pg.screenshot(path=str(d/f"mock-{n}-{tag}-{name}.png"))
        pg.close()
    b.close()
print("ok", n, tag)
