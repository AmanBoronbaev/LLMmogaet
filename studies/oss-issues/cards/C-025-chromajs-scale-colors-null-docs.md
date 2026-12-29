# C-025 — Documentation clarification: scale.colors(n, null) preserves scale.out format

**Status:** submitted as documentation clarification only within owner scoped authorization. 10,646 stars. Release 3.3.2 published 29 Dec 12:27:59 UTC and HEAD 3b861b403bb0fd3348914a6b9f4ebdfa6844e85e actual separately downloaded release/HEAD bundles executed, identical dist blob SHA 46d3cf45598dbf78d819cb73663021a9138d5ccd (Node24.24 and independently isolated JS runtime). [Runnable sample](../repros/chroma_scale_colors_null_docs.mjs).

Crucial distinction: [freshly merged PR #438](https://github.com/gka/chroma.js/pull/438), merged 29 Dec 12:04:18 UTC, deliberately preserves output for unformatted samples. Its regression test expects f.colors(1,null) returns hex strings when the scale has .out('hex'). Therefore this is **not** a request to change runtime behavior or reproduce another issue. It concerns the unchanged public docs only: [current docs on scale.colors and scale.out](https://github.com/gka/chroma.js/blob/3b861b403bb0fd3348914a6b9f4ebdfa6844e85e/docs/src/index.md#L1040-L1062) promise null returns Color instances and say scale.out does not change the format of scale.colors. These sentences are now misleading when scale has .out. Actual configured colors(3,null) gives three strings; plain scale returns three Color objects; colors(3,'rgb') overrides output as expected. This matters when a consumer reuses a scale with .out('hex') for CSS and expects Color methods for legend/postprocessing.

All-state searches scale.colors + out/null/docs, colors/out/null, output colors objects: no docs-only report found. #438 linked explicitly so no argument that behavior defect itself is novel; older #136 involved returning Color objects and another rgba discussion, not the current docs correction. Current repo no CONTRIBUTING/AGENTS/AI-specific prohibition/issue template found, direct issues/discussions checked no pinned rule and org default .github not found. This may be proposed as small documentation clarification only, if accepted by coordinator; do not file an algorithm/runtime bug or create a PR without request.

## Original reviewed draft (documentation clarification only)

**Clarify scale.colors(n, null) behavior when the scale has a configured output format**

The current docs say both that passing null as format returns Color instances and that scale.out doesn't change scale.colors output ([scale.colors and scale.out](https://github.com/gka/chroma.js/blob/3b861b403bb0fd3348914a6b9f4ebdfa6844e85e/docs/src/index.md#L1040-L1062)). After the intended behavior clarified by #438, those claims have an exception.

```js
import chroma from 'chroma-js';
const configured = chroma.scale(['white','black']).out('hex');
const plain = chroma.scale(['white','black']);
console.log(configured.colors(3,null).map(x => typeof x));
console.log(plain.colors(3,null).map(x => typeof x));
console.log(configured.colors(3,'rgb'));
```

The first line prints three strings, the second three objects, and the third still returns RGB arrays. Verified on released 3.3.2 and current HEAD. #438 deliberately preserves the scale's configured output for unformatted samples including null, so I'm **not requesting a runtime change**. Would it help to clarify in the docs that null bypasses the palette format but retains any scale.out format, and that Color instances require an unconfigured scale (e.g. out(null))? This avoids confusion for callers expecting to use Color-object methods after sampling a CSS-formatted scale.

Disclosure: Standalone reproductions and documentation comparison were performed using OpenAI Astra 6.2 AI assistance under the account owner's authorized scope. No personal execution or production-incident claim. [Research record](https://github.com/AmanBoronbaev/LLMmogaet/blob/study/oss-issues/studies/oss-issues/cards/C-025-chromajs-scale-colors-null-docs.md).


Final-slot authorization recorded after the GPX issue was verified; no further issue may be filed for this study beyond the goal of 15. The publisher presented a documentation-only clarification with the merged #438 behavior acknowledged. No separate claim of a new runtime defect.


**Verified submission:** [Chroma.js #472](https://github.com/gka/chroma.js/issues/472), 2026-12-29T21:55:09Z. Author AmanBoronbaev; explicit AI disclosure; open, 0 comments at registration. Explicitly references merged #438 and requests docs clarification, not runtime change. The 15-issue ceiling is now reached; no further filings.
