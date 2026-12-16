#!/usr/bin/env python3
"""Language Gift package verification."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
fails = []

def check(name, cond):
    print(("ok - " if cond else "FAIL - ") + name)
    if not cond:
        fails.append(name)

required = [
    "README.md", "LICENSE", "index.html",
    "docs/GIFT-FA.md", "docs/GIFT-EN.md", "docs/HONEST-FA.md", "docs/HONEST-EN.md",
    "docs/LANGUAGE-PACK-STANDARD.md",
    "examples/my-language.json", "examples/share-texts.md",
    "locales/README.md", "locales/fa.json", "locales/en.json", "locales/template.json",
    "locales/manifest.json", "locales/pack-tools.js", "locales/packs.js",
    "tests/pack-tools.test.cjs", "tests/verify.py", "tools/build-locales.py",
]
for rel in required:
    check("exists " + rel, (ROOT / rel).is_file())

fa = json.loads((ROOT / "locales/fa.json").read_text(encoding="utf-8"))
en = json.loads((ROOT / "locales/en.json").read_text(encoding="utf-8"))
template = json.loads((ROOT / "locales/template.json").read_text(encoding="utf-8"))
manifest = json.loads((ROOT / "locales/manifest.json").read_text(encoding="utf-8"))

def shape(obj):
    if isinstance(obj, dict):
        return {k: shape(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [shape(x) for x in obj]
    return type(obj).__name__

check("fa/en key parity", shape(fa) == shape(en))
check("fa is rtl, en is ltr", fa["meta"]["dir"] == "rtl" and en["meta"]["dir"] == "ltr")
check("both safetyReviewed", fa["meta"]["safetyReviewed"] and en["meta"]["safetyReviewed"])
check("3 steps", len(fa["steps"]) == 3 and len(en["steps"]) == 3)
check("4 quiz questions", len(fa["quiz"]) == 4 and len(en["quiz"]) == 4)
check("quiz correct indexes valid",
      all(0 <= q["correct"] < len(q["options"]) for q in fa["quiz"] + en["quiz"]))
check("template meta blank", template["meta"]["code"] == "xx" and not template["meta"]["safetyReviewed"])
check("template strings blank", template["ui"]["title"] == "" and template["safety"]["secrets"] == "")
check("manifest lists fa+en", [p["code"] for p in manifest["packs"]] == ["fa", "en"])

html = (ROOT / "index.html").read_text(encoding="utf-8")
for marker in ["editorRows", "validateBtn", "applyBtn", "exportBtn", "giftCanvas",
               "packFile", "locales/packs.js", "locales/pack-tools.js"]:
    check("index has " + marker, marker in html)
check("no tracking scripts", "google-analytics" not in html and "gtag" not in html)

secret_re = re.compile(r"(sk-[A-Za-z0-9]{16,}|ghp_[A-Za-z0-9]{16,}|AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----)")
dirty = []
for path in ROOT.rglob("*"):
    if path.is_file() and path.suffix in {".md", ".html", ".js", ".json", ".py", ".cjs"}:
        if secret_re.search(path.read_text(encoding="utf-8", errors="ignore")):
            dirty.append(str(path.relative_to(ROOT)))
check("secret scan clean", not dirty)

print()
if fails:
    print("FAIL:", len(fails), fails)
    sys.exit(1)
print("ALL CHECKS PASS")
