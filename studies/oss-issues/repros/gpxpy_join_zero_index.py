import gpxpy

xml = '<gpx version="1.1" creator="example" xmlns="http://www.topografix.com/GPX/1/1"><trk>' + ''.join(
    f'<trkseg><trkpt lat="{n}" lon="0"/></trkseg>' for n in (10, 20, 30)
) + '</trk></gpx>'

for args in [(1,0), (1,), (1,2), (0,1)]:
    t = gpxpy.parse(xml).tracks[0]
    t.join(*args)
    print(args, [[p.latitude for p in seg.points] for seg in t.segments])
