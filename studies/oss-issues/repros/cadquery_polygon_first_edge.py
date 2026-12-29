"""Measure a circumscribed polygon by walking along its perimeter.
On Linux with Python 3.12, install CadQuery 2.8.0 into its own environment
before running. This ordinary CAD example does not write a model or use the network.
"""
import cadquery as cq

def xy(point):
    return tuple(round(c, 5) + 0.0 for c in point.toTuple()[:2])

for sides in (4, 6):
    poly = cq.Workplane("XY").polygon(sides, 10, circumscribed=True)
    wire = poly.val()
    print(sides, "first", xy(wire.positionAt(0.5 / sides)),
          "last", xy(wire.positionAt(1 - 0.5 / sides)),
          "rightmost", xy(poly.edges(">X").val().Center()))
