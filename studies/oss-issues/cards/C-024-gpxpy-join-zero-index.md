# C-024 — GPXTrack.join treats explicit second segment index 0 as omitted

**Status:** submitted within owner scoped authorization. 1,111 stars, active default dev HEAD f8a8a9c9f0086ebc65f5c7ffb22deace91e172bf (last push 27 Dec 2026). Actually executed both latest released gpxpy 1.6.2 and exact checked-out current dev source on Python3.12.16 Linux6.18.64, XML parser stdlib (lxml absent). Valid self-contained GPX1.1 track with three segments of distinct latitude values; no user-private data. [Runnable repro including GPX](../repros/gpxpy_join_zero_index.py).

Actual both versions: GPXTrack.join(1,0) yields [[10.0],[20.0,30.0]]. Expected per explicit index and [docstring](https://github.com/tkrajina/gpxpy/blob/f8a8a9c9f0086ebc65f5c7ffb22deace91e172bf/gpxpy/gpx.py#L1631-L1663): first/second chosen segments joined, not next unless second omitted. Thus [[20.0,10.0],[30.0]], preserving documented first-before-second order. A two-segment control join(1,0) wrongly no-ops. join(1) and join(1,2) produce [[10],[20,30]] as expected. join(0,1) produces [[10,20],[30]]. Implementation uses if not track_segment_no_2, conflating explicit zero and omission. Actual concern: ordinary index-based editing of a GPS track may change the wrong segment instead of the specified one, with no exception.

Duplicate searches all issue/PR states GPXTrack.join, track_segment_no_2, join zero/index 0, join segment, merge segments, join first. #263 concerns external Garmin behavior and does not call gpxpy.join; #130 UTF8 unrelated; no exact known duplicate. Repo CONTRIBUTING specifically welcomes issues and asks for reproducing code and GPX; [current AGENTS.md](https://github.com/tkrajina/gpxpy/blob/f8a8a9c9f0086ebc65f5c7ffb22deace91e172bf/AGENTS.md) is developer command guidance and has no issue author requirement. [Contributing](https://github.com/tkrajina/gpxpy/blob/f8a8a9c9f0086ebc65f5c7ffb22deace91e172bf/CONTRIBUTING.md). No pinned issue seen by worker on public issue list, Discussions disabled. Owner in #294 wants real bug data before feature requests; supplied minimal synthetic valid GPX. No AI-specific ban or personal-use requirement found; disclose AI and do not claim owner personally ran it.

## Original reviewed draft

**GPXTrack.join ignores an explicit second segment index of 0**

GPXTrack.join(1, 0) unexpectedly joins the second and third segments instead of segments 1 and 0. The documented next-segment default should be applied only if the second index is omitted.

```python
import gpxpy

xml = '<gpx version="1.1" creator="example" xmlns="http://www.topografix.com/GPX/1/1"><trk>' + ''.join(
    f'<trkseg><trkpt lat="{n}" lon="0"/></trkseg>' for n in (10, 20, 30)
) + '</trk></gpx>'

for args in [(1,0), (1,), (1,2), (0,1)]:
    t = gpxpy.parse(xml).tracks[0]
    t.join(*args)
    print(args, [[p.latitude for p in seg.points] for seg in t.segments])
```

Actual on 1.6.2 and current dev f8a8a9c9f0086ebc65f5c7ffb22deace91e172bf (Python3.12.16/Linux, stdlib XML parser, no lxml):
- (1, 0) -> [[10.0], [20.0, 30.0]]
- (1,) and (1, 2) -> [[10.0], [20.0, 30.0]]
- (0, 1) -> [[10.0, 20.0], [30.0]]

Expected first result joins explicitly selected segments 1 and 0: [[20.0,10.0],[30.0]]. Last three results are correct controls. With only two segments, join(1,0) instead leaves them unchanged. This matters when callers manipulate tracks by explicit indices: the wrong segment can be altered without warning. The source [looks to use a truth-value check](https://github.com/tkrajina/gpxpy/blob/f8a8a9c9f0086ebc65f5c7ffb22deace91e172bf/gpxpy/gpx.py#L1631-L1663), so index 0 is treated as not provided. Checking specifically for omitted/None instead would distinguish those cases.

Disclosure: OpenAI Astra 6.2 AI assistance identified, executed, checked for duplicates and drafted this minimal valid synthetic GPX reproduction under the account owner's scope authorization. No claim of personal execution or production incident. [Research evidence](https://github.com/AmanBoronbaev/LLMmogaet/blob/study/oss-issues/studies/oss-issues/cards/C-024-gpxpy-join-zero-index.md).


**Verified submission:** [gpxpy #364](https://github.com/tkrajina/gpxpy/issues/364), 2026-12-29T21:54:00Z. Author AmanBoronbaev; explicit AI disclosure, open, 0 comments at registration. Not yet a maintainer-confirmed fix.
