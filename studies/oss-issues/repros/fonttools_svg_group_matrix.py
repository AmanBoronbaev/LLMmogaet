from fontTools.svgLib.path import SVGPath
from fontTools.pens.recordingPen import RecordingPen
from fontTools import __version__
import sys
XML='<svg xmlns="http://www.w3.org/2000/svg">%s</svg>'
PATH='<path d="M1 1 L3 1 L3 3 L1 3 Z"/>'
M='transform="matrix(1,0,0,1,20,30)"'
def draw(inner):
    pen=RecordingPen()
    SVGPath.fromstring(XML % inner).draw(pen)
    return pen.value
group=draw(f'<g {M}>{PATH}</g>')
flat=draw(PATH.replace('<path',f'<path {M}'))
control=draw(PATH)
print(__version__, sys.version.split()[0])
print('Group',group)
print('Flat',flat)
print('None',control)
assert flat[0] == ('moveTo',((21.,31.),))
assert group==control and group != flat
