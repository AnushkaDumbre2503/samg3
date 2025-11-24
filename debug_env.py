import sys
import os
import site
import importlib.util

print("--- DIAGNOSTIC REPORT ---")
print(f"1. Python Executable being used:\n   {sys.executable}")
print(f"\n2. Current Working Directory:\n   {os.getcwd()}")

print("\n3. Where is Python looking for libraries? (sys.path):")
for p in sys.path:
    print(f"   - {p}")

print("\n4. Checking for 'segment_geospatial' specifically:")
# Check if Python can 'see' the spec even if import fails
spec = importlib.util.find_spec("segment_geospatial")
if spec:
    print(f"   FOUND! Specs: {spec}")
    print(f"   Origin: {spec.origin}")
else:
    print("   NOT FOUND. Python cannot see this module anywhere in the lists above.")

print("\n5. Checking site-packages on disk manually:")
# Look physically on the hard drive where pip usually puts things
for path in site.getsitepackages():
    potential_path = os.path.join(path, "segment_geospatial")
    if os.path.exists(potential_path):
        print(f"   Physically found folder at: {potential_path}")
        print(f"   Contents: {os.listdir(potential_path)[:5]}...") 
    else:
        print(f"   No 'segment_geospatial' folder in: {path}")

print("-------------------------")