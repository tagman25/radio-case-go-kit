#!/usr/bin/env python3
"""Decode base64-encoded STL files in this repo to proper binary STLs."""
import base64
import os

files = [
    "rf_fixed_cradle_velcro.stl.b64",
    "tuner_hinge_base_final.stl.b64",
    "tuner_tilt_plate_final.stl.b64",
    "head_lid_mount_plate.stl.b64",
]

for b64file in files:
    if not os.path.exists(b64file):
        print(f"Skipping {b64file} (not found)")
        continue
    with open(b64file, "r") as f:
        data = base64.b64decode(f.read().strip())
    out = b64file.replace(".b64", "")
    with open(out, "wb") as f:
        f.write(data)
    print(f"Wrote {out} ({len(data)} bytes)")
