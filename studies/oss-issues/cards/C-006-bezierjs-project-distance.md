# C-006 — Bezier.js projected point and distance disagree at an endpoint

**Status:** submitted with owner approval. 2026-12-29T20:31:07.432Z. 1,879 stars observed. Actual Node.js 24.24.0 npm bezier-js 6.1.4 and [HEAD 4e767299184ab4079dc8d7c970020103db14f431](https://github.com/Pomax/bezierjs/blob/4e767299184ab4079dc8d7c970020103db14f431/src/bezier.js#L274-L302). [Minimal reproduction](../repros/bezierjs_project_distance.cjs).

[Maintainer definition #152](https://github.com/Pomax/bezierjs/issues/152): the d property is the projection vector's length. [#199](https://github.com/Pomax/bezierjs/issues/199) proposes allowing unclamped t, not disagreement of d with the default clamped returned point; [#120](https://github.com/Pomax/bezierjs/issues/120) concerns early-exit projection fixed in v2.5.1 and [#115](https://github.com/Pomax/bezierjs/issues/115) concerns older 3D calculation. Searched project/distance, project in title, closest point, mdist, endpoints in issues and PRs across all states.

[Project welcomes issues](https://github.com/Pomax/bezierjs); [maintainer comment on AI disclosure in #225](https://github.com/Pomax/bezierjs/pull/225#issuecomment-7380568827) is directly relevant. A previous contribution is not a blanket exemption. Review the concrete reproducible example and disclose AI.

## Original reviewed draft (before publication)

**project() can report the distance to an extrapolated point rather than the returned endpoint**

On a quadratic curve from (0,0) through (5,4) to (10,0), projecting a point just beyond the end produces an endpoint with t=1, but the d property differs markedly from the distance from the query point to that endpoint.

```js
const {Bezier}=require('bezier-js');const b=new Bezier(0,0,5,4,10,0),p={x:10.1,y:-.08};const q=b.project(p);console.log(q.x,q.y,q.t,q.d,Math.hypot(q.x-p.x,q.y-p.y));const r=b.project({x:5,y:2});console.log(r.x,r.y,r.t,r.d);
```

Node.js 24.24.0, bezier-js 6.1.4 and current default source at `4e767299184ab4079dc8d7c970020103db14f431`. Actual first output: `10 0 1 0.0007999999999910162 0.1280624847486567`. The on-curve control produces (5,2), t=0.5, d=0. By [#152](https://github.com/Pomax/bezierjs/issues/152), d is the length of the projection vector. Thus, if the returned point is (10,0), d should be approximately 0.12806, not 0.0008. This is not about requesting an unclamped t (as in #199); it is the inconsistency between the returned endpoint and distance in the existing default API. Hit-testing/snapping callers that inspect d will think a query is far closer to the returned curve point than it really is. The current workaround is to recompute Euclidean distance to q after calling project().

The final code at [project()](https://github.com/Pomax/bezierjs/blob/4e767299184ab4079dc8d7c970020103db14f431/src/bezier.js#L274-L302) clamps t after the distance is found. Recomputing distance from the clamped point would preserve consistency. No production incident is claimed.

Disclosure: The issue was identified, reproduced, checked against related reports, and drafted using OpenAI Astra 6.2 AI assistance.


**Upstream publication:** [Pomax/bezierjs #226](https://github.com/Pomax/bezierjs/issues/226), 2026-12-29T20:38:01Z. Owner approved. Verified via GitHub API, account AmanBoronbaev, explicit AI disclosure. State open; 0 comments at registration. No maintainer confirmation inferred.
