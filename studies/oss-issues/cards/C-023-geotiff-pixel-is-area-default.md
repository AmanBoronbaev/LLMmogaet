# C-023 — GeoTIFF.js pixelIsArea ignores the default when raster GeoKey is absent

**Status:** submitted under owner authorized scope. 1,065 stars at observation. Stable npm geotiff 3.0.5 and actual unmodified default HEAD ff1a19cf22946b75d8936ce81d9c9a5f22dc8d23 (package version 3.1.0) independently executed on Node.js 24.24.0; HEAD TS5.9.3 transpile hook solely resolves mixed source modules; no source edits. [Runnable code](../repros/geotiff_pixel_is_area_default.mjs). Valid miniature geographic raster with a model tiepoint and pixel-scale tags; compare absent vs explicit raster key 1 or 2.

Results on release and HEAD: absent -> false, explicit 1 -> true, explicit 2 -> false. Bounding-box control same [74.58,42.83,74.6,42.87]. GeoTIFF 1.1 Section [7.2.1](https://docs.ogc.org/is/19-008r4/19-008r4.html#_requirements_class_gtrastertypegeokey) describes use of raster type key as highly recommended, not mandated (contrast GTModelTypeGeoKey in §7.2.2). Annex [B.2.2](https://docs.ogc.org/is/19-008r4/19-008r4.html#_pixelisarea_raster_space) identifies PixelIsArea as the default raster space. This is significant when a caller uses pixelIsArea to decide corner-versus-center handling, but there is no claim of observed half-pixel visual misalignment. Explicit unknown zero is distinct from a missing key, so scope narrowly covers missing key only. [Implementation](https://github.com/geotiffjs/geotiff.js/blob/ff1a19cf22946b75d8936ce81d9c9a5f22dc8d23/src/geotiffimage.js#L1029-L1035) compares to 1 without considering default.

Final duplicate checks all-state issues and PRs: pixelIsArea/RasterPixelIsArea/PixelIsPoint no exact, GTRasterTypeGeoKey returns unrelated #384, #157 and #256, pixel area default unrelated readRasters performance #179. Current issue page visibly no pinned project-specific eligibility policy; Discussions disabled; root COMMUNITY.md contains only package links; no CONTRIBUTING/AGENTS/issue template or org .github found. No AI restriction discovered; disclose AI and scope without personal-test claim.

## Original reviewed draft

**pixelIsArea() returns false when GTRasterTypeGeoKey is absent**

GeoTIFF 1.1 describes PixelIsArea as the default raster space ([Annex B.2.2](https://docs.ogc.org/is/19-008r4/19-008r4.html#_pixelisarea_raster_space)); use of GTRasterTypeGeoKey is recommended but not mandatory ([§7.2.1](https://docs.ogc.org/is/19-008r4/19-008r4.html#_requirements_class_gtrastertypegeokey)). However opening an otherwise georeferenced raster with that optional key omitted makes pixelIsArea() return false, which is also the result for an explicit PixelIsPoint key.

```js
import { fromArrayBuffer, writeArrayBuffer } from 'geotiff';
const base = {
  width: 2, height: 2,
  ModelPixelScale: [0.01,0.02,0],
  ModelTiepoint: [0,0,0,74.58,42.87,0],
  GTModelTypeGeoKey: 2, GeographicTypeGeoKey: 4326
};
for (const key of [undefined,1,2]) {
  const metadata = key === undefined ? {...base} : {...base,GTRasterTypeGeoKey:key};
  const tiff = await writeArrayBuffer(new Uint8Array([1,2,3,4]), metadata);
  const image = await (await fromArrayBuffer(tiff)).getImage();
  console.log(key,image.getGeoKeys(), image.pixelIsArea());
}
```

Reproduced on geotiff 3.0.5 and current default source ff1a19cf22946b75d8936ce81d9c9a5f22dc8d23, Node.js 24.24.0.

Actual: missing key false; key=1 true; key=2 false. Expected: missing key true (default), key=1 true, key=2 false. The concern is the behavior of this API, which could affect corner/center interpretation by consumers. The comparison appears to only recognize an explicitly supplied key of 1 ([source](https://github.com/geotiffjs/geotiff.js/blob/ff1a19cf22946b75d8936ce81d9c9a5f22dc8d23/src/geotiffimage.js#L1029-L1035)). Not asking to treat explicitly unknown key 0 as valid area.

Disclosure: OpenAI Astra 6.2 AI assistance created, independently ran and checked this synthetic reproduction under the account owner's authorized scope, no claim of personal execution or production incident. [Evidence record](https://github.com/AmanBoronbaev/LLMmogaet/blob/study/oss-issues/studies/oss-issues/cards/C-023-geotiff-pixel-is-area-default.md).


**Verified submission:** [GeoTIFF.js #588](https://github.com/geotiffjs/geotiff.js/issues/588), 2026-12-29T21:52:48Z. Author AmanBoronbaev; explicit AI assistance, open, 0 comments at registration. Not yet a maintainer confirmation.
