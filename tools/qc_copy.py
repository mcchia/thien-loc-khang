#!/usr/bin/env python3
"""Copy QC for the company pages. Run: python3 tools/qc_copy.py"""
import re, sys, importlib.util
from pathlib import Path
spec = importlib.util.spec_from_file_location("b", Path(__file__).with_name("build_pages.py")); b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
EN_WORDS = re.compile(r"\b(the|and|with|for|quality|request|sample|product|rice|our|your)\b", re.I)
BANNED = ["0111026839", "Jasmine", "5% tấm", "thành lập", "Trụ sở", "Hà Nội", "Hanoi", "founded", "head office", "nhà máy của chúng tôi", "our factory", "tốt nhất", "số 1 ", "hàng đầu", "leading", "best quality"]
SKIP = {"lang", "root", "self_url", "og_locale", "brand", "s4v"}
bad = 0
for name, d in (("VI", b.VI), ("EN", b.EN)):
    for k, v in d.items():
        if k in SKIP: continue
        txt = re.sub(r"<[^>]+>", " ", v)
        for w in BANNED:
            if w.lower() in txt.lower(): print(f"{name}.{k}: banned '{w}': {txt}"); bad += 1
        if name == "VI" and EN_WORDS.search(txt) and "Incoterms" not in txt and "GS1" not in txt and "Rice Trader" not in txt and k not in ("src_en",):
            print(f"VI.{k}: English word? {txt}"); bad += 1
        if name == "VI" and re.search(r"\d\.\d", txt) and "E. coli" not in txt: print(f"VI.{k}: use comma decimals: {txt}"); bad += 1
        if "&" in txt or "·" in txt: print(f"{name}.{k}: avoid & or ·: {txt}"); bad += 1
        if k.endswith("_h2") and len(txt.split()) > 8: print(f"{name}.{k}: heading > 8 words: {txt}"); bad += 1
print("QC OK" if not bad else f"{bad} issue(s)"); sys.exit(1 if bad else 0)
