# build_all.py - Master build runner for ICADIS 2028 website
import subprocess
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
scripts = [
    "make_index.py",
    "make_about.py",
    "make_committee.py",
    "make_tracks.py",
    "make_submission.py",
    "make_registration.py",
    "make_speakers.py",
    "make_venue.py",
    "make_contact.py"
]

print("=== Rebuilding ICADIS 2028 Website ===")
for s in scripts:
    p = os.path.join(base_dir, s)
    if os.path.exists(p):
        res = subprocess.run(["python", p], capture_output=True, text=True)
        print(f"[{s}] {res.stdout.strip()}")
print("=== Build Completed Successfully ===")