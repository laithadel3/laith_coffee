"""Download the Poly Haven (CC0) assets hotel_scene.py uses.

Usage: python3 ph_fetch.py OUT_DIR  ->  OUT_DIR/models, OUT_DIR/textures, OUT_DIR/hdri
"""
import json
import os
import sys
import urllib.request

ROOT = sys.argv[1]
MODELS = ["mid_century_lounge_chair", "modern_arm_chair_01", "modern_ceiling_lamp_01",
          "modern_wooden_cabinet", "potted_plant_02", "ceramic_vase_01", "ceramic_vase_03",
          "side_table_01", "modern_coffee_table_01"]
TEXTURES = {"herringbone_parquet": "2k", "marble_01": "2k", "velour_velvet": "1k",
            "rough_linen": "1k", "smoked_walnut_veneer": "2k", "beige_wall_001": "1k"}
HDRIS = {"kloppenheim_06_puresky": "4k"}


def get(url, dest):
    if os.path.exists(dest) and os.path.getsize(dest) > 0:
        return
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": "asset-fetch/1.0"})
    with urllib.request.urlopen(req, timeout=120) as r, open(dest + ".part", "wb") as f:
        while chunk := r.read(1 << 20):
            f.write(chunk)
    os.replace(dest + ".part", dest)


def files(asset_id):
    req = urllib.request.Request(f"https://api.polyhaven.com/files/{asset_id}",
                                 headers={"User-Agent": "asset-fetch/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


for m in MODELS:
    d = files(m)["blend"]["1k"]["blend"]
    base = os.path.join(ROOT, "models", m)
    get(d["url"], os.path.join(base, os.path.basename(d["url"])))
    for rel, info in d.get("include", {}).items():
        get(info["url"], os.path.join(base, rel))
    print("model", m)

for t, res in TEXTURES.items():
    d = files(t)
    for mapname in ("Diffuse", "nor_gl", "Rough"):
        info = d[mapname][res]["jpg"]
        get(info["url"], os.path.join(ROOT, "textures", t, f"{mapname}.jpg"))
    print("texture", t)

for h, res in HDRIS.items():
    info = files(h)["hdri"][res]["hdr"]
    get(info["url"], os.path.join(ROOT, "hdri", f"{h}_{res}.hdr"))
    print("hdri", h)
