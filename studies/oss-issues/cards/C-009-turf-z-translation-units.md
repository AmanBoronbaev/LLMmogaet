# C-009 — Turf transformTranslate disagrees with its documented vertical units

**Status:** submitted with owner approval. 10,600 stars observed. Actual npm @turf/turf 7.5.1 on Node.js 24.24.0 and package TypeScript compiled from fresh [HEAD 8ca25b34d6464b26169a62f054e2afbb95ac723e](https://github.com/Turfjs/turf/blob/8ca25b34d6464b26169a62f054e2afbb95ac723e/packages/turf-transform-translate/index.ts#L18-L22) against release dependencies. [Executable example](../repros/turf_z_translation.cjs), [GeoJSON input](../repros/turf_z_point.geojson).

JSDoc describes zTranslation units as matching distance units. [GeoJSON CRS spec RFC7946 §4](https://datatracker.ietf.org/doc/html/rfc7946#section-4) defines height in meters; direct calls for a 1 km and a 1000 m vertical shift give 101 and 1100 from initial height 100. Existing [fixture using miles](https://github.com/Turfjs/turf/blob/8ca25b34d6464b26169a62f054e2afbb95ac723e/packages/turf-transform-translate/test/in/z-translation.geojson) deliberately exercises raw coordinate addition. Therefore the modest proposal should correct documentation and provide an example, **not** demand breaking runtime behavior. Searches across all issue/PR states: zTranslation units, zTranslation meters, altitude translate kilometers, vertical units in:title. [#2190](https://github.com/Turfjs/turf/issues/2190) addresses 2D versus 3D geometry; our point already has a Z coordinate. No directly overlapping report found in returned results. [Contributing](https://github.com/Turfjs/turf/blob/master/docs/CONTRIBUTING.md), [issue template](https://github.com/Turfjs/turf/blob/master/.github/ISSUE_TEMPLATE.md) require reproducible GeoJSON input (linked above). No affirmative AI permission claimed; final review and duplicate checks before posting.

## Original reviewed draft (before publication)

**transformTranslate: zTranslation uses raw height units even when options.units is kilometers**

For an existing 3D GeoJSON point, zTranslation is described as using the same units as distance ([source JSDoc](https://github.com/Turfjs/turf/blob/8ca25b34d6464b26169a62f054e2afbb95ac723e/packages/turf-transform-translate/index.ts#L18-L22)). In 7.5.1, and on the TypeScript package from current default HEAD, equivalent vertical shifts in kilometers and meters produce different heights, with the shift apparently added directly to the Z coordinate.

```js
const t=require('@turf/turf');
const p=t.point([21,40,100]);
const z=(n,units)=>t.transformTranslate(p,0,0,{zTranslation:n,units}).geometry.coordinates[2];
console.log(z(1,'kilometers'),z(1000,'meters'));
```

Actual: 101, 1100. Given the current documentation and [GeoJSON's meter-based height](https://datatracker.ietf.org/doc/html/rfc7946#section-4), both calls might be expected to produce 1100. However, the existing miles-based fixture indicates that direct adjustment of the Z coordinate is intentional. Rather than change longstanding behavior, would it make sense to clarify that zTranslation is in the existing coordinate's height units (meters for standard GeoJSON) independently of the horizontal distance units? Adding an example where zTranslation=1000 with units='kilometers' would avoid unexpected altitude placement when using kilometers for horizontal shifts.

Input: [minimal .geojson on study branch](https://raw.githubusercontent.com/AmanBoronbaev/LLMmogaet/study/oss-issues/studies/oss-issues/repros/turf_z_point.geojson). No need to use external Gist. The issue concerns a 3D point; #2190 discusses a different question about 2D inputs.

Disclosure: This case was found, reproduced and drafted with OpenAI Astra 6.2 AI assistance, not from a claimed production incident.


**Owner approval:** On 2026-12-29 UTC the owner approved this exact report for submission, including AI disclosure. Final checks found no exact duplicates; publication is recorded below.


**Verified upstream publication:** [Turfjs/turf #3269](https://github.com/Turfjs/turf/issues/3269), 2026-12-29T20:47:39Z. Author AmanBoronbaev; issue body discloses Astra 6.2 AI assistance. GitHub API confirmed state open, 0 comments at the registration check. No maintainer confirmation inferred.
