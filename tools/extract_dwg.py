import ezdxf
import sys
import os

doc = ezdxf.readfile(r"C:\Users\Administrator\Desktop\罗奇堡装修图纸.dwg")
print(f"DWG loaded OK")
print(f"DXF version: {doc.dxfversion}")
print(f"Layers: {[l.dxf.name for l in doc.layers]}")
msp = doc.modelspace()
print(f"Modelspace entities: {len(list(msp))}")

# Print bounding box
bbox = msp.bbox()
if bbox:
    print(f"Bounding box: min={bbox.extmin}, max={bbox.extmax}")

# Print first few entities to understand structure
for i, e in enumerate(msp):
    if i < 10:
        print(f"  Entity {i}: {e.dxftype()} at {e.dxf.get('location', e.dxf.get('insert', '?'))}")
