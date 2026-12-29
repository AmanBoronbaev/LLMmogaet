# C-004 — FontTools silently ignores inherited SVG matrix transforms

**Status:** submitted with owner approval. Reproduction and research were performed using Astra 6.2 (AI assistance). No claim of use in production. Checked 2026-12-29T20:29:51.110Z.

- [fonttools/fonttools](https://github.com/fonttools/fonttools), 5393 stars at the observation.
- CPython 3.12.16/Linux x86_64; FontTools 4.69.1 published wheel, stock 4.61.1, and source HEAD `9d16e6f8b80128236203ac41b7e528cd135b2580` (prints 4.69.2.dev0).
- [Runnable minimal reproduction](../repros/fonttools_svg_group_matrix.py), no server, downloaded test data or optional dependencies. All two checks (release and HEAD) actually run.
- Public contract: [SVG 1.1 §7.4](https://www.w3.org/TR/SVG11/coords.html#EstablishingANewUserSpace) says transforms on ancestor containers affect descendant coordinates. [SVGPath publicly describes drawing SVG path elements](https://github.com/fonttools/fonttools/blob/9d16e6f8b80128236203ac41b7e528cd135b2580/Lib/fontTools/svgLib/path/__init__.py#L11-L35). Uses only the already implemented matrix transform syntax, not the unsupported translate/rotate shorthand; history [#1571](https://github.com/fonttools/fonttools/issues/1571), [#3651](https://github.com/fonttools/fonttools/issues/3651) covers additional transform syntax. [#4567](https://github.com/fonttools/fonttools/issues/4567) is about empty path/points overriding preceding transforms and separate defects. [#4527](https://github.com/fonttools/fonttools/issues/4527) covers extra contours in unused definitions, not moved geometry. No identical issue found by searches across issues and PRs, including closed: SVGPath transform group, svgLib group, nested SVG transforms, SVG transform, g element, svgLib is:issue. Absence is not proved. There is a limitation possibility: SVGPath may intentionally support limited SVG, so explicitly ask whether group support is in scope; do not assert an officially supported full SVG parser.
- [Contributing](https://github.com/fonttools/fonttools/blob/9d16e6f8b80128236203ac41b7e528cd135b2580/CONTRIBUTING.md) directs bug reports to Issues. [AGENTS.md](https://github.com/fonttools/fonttools/blob/9d16e6f8b80128236203ac41b7e528cd135b2580/AGENTS.md) discourages contribution graph padding and asks to identify real benefits. This is a silent change in position of normal non-degenerate contours produced by grouped SVG art, not hypothetical malformed input. No AI prohibition in reviewed files and no issue template observed in checkout; no affirmative blanket permission inferred. Owner must read and approve (and be able to respond).

## Original reviewed draft (before publication)

**svgLib: SVGPath.draw silently drops an inherited group matrix transform**

Importing two visually equivalent simple SVG paths through SVGPath gives different contour coordinates depending on whether the matrix transform is written directly on the path or inherited from its enclosing group.

Here is a small reproducible example on Python 3.12.16 using fonttools 4.69.1, also reproduced on `9d16e6f8b801`:

```python
from fontTools.svgLib.path import SVGPath
from fontTools.pens.recordingPen import RecordingPen

path = '<path d="M1 1 L3 1 L3 3 L1 3 Z"/>'
matrix = 'transform="matrix(1,0,0,1,20,30)"'

def coordinates(inner):
    svg = '<svg xmlns="http://www.w3.org/2000/svg">' + inner + '</svg>'
    pen = RecordingPen()
    SVGPath.fromstring(svg).draw(pen)
    return pen.value[0]

print(coordinates(f'<g {matrix}>{path}</g>'))
print(coordinates(path.replace('<path', f'<path {matrix}')))
```

Actual:

```
('moveTo', ((1.0, 1.0),))
('moveTo', ((21.0, 31.0),))
```

Expected: both should give `(21.0, 31.0)` if group transformations are supported. The [SVG spec](https://www.w3.org/TR/SVG11/coords.html#EstablishingANewUserSpace) applies the ancestor transform to the child's coordinate system. I chose the matrix syntax because svgLib already supports it on the path itself, and do not mean to conflate this with supporting additional transform functions. The practical consequence is that contour positions change silently when a shape is wrapped in a transformed group. This matters to anyone importing paths from SVG editing workflows; copying/baking the ancestor matrix onto each individual path works around this simple translation case.

It looks like SVGPath.draw iterates all elements without retaining the enclosing transform, while PathBuilder skips elements that have no shape handler ([source](https://github.com/fonttools/fonttools/blob/9d16e6f8b80128236203ac41b7e528cd135b2580/Lib/fontTools/svgLib/path/__init__.py#L51-L64)). Is inheriting these matrix transforms within SVGPath's intended scope? If not, an explicit documentation limitation or warning would help prevent silent geometry changes.

Disclosure: This minimal case was identified, reproduced, searched for duplicates and drafted with AI assistance (OpenAI Astra 6.2); it is not a report from production use.


**Upstream publication:** [fonttools/fonttools #4618](https://github.com/fonttools/fonttools/issues/4618), 2026-12-29T20:36:56Z. Owner approved. Verified via GitHub API, account AmanBoronbaev, explicit AI disclosure. State open; 0 comments at registration. No maintainer confirmation inferred.
