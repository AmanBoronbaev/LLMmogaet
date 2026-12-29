# C-020 — Mapbox Supercluster 9.x drops altitude from unclustered point

**Status:** policy/authorization hold. No external submission. 2,396 stars; actual npm 8.0.1, 9.1.0 and unmodified exact HEAD 641713a579c6bdbc5b588ac8a61b1552ccb21311 executed using Node. Minimal input is ordinary valid 3D GeoJSON Point; above the configured maxZoom it should be returned as an original unclustered point.

```js
const p = {type:'Feature',id:'a',properties:{name:'roof'},geometry:{type:'Point',coordinates:[74.58,42.87,100]}};
console.log(new Supercluster({maxZoom:10}).load([p]).getClusters([-180,-90,180,90],11)[0].geometry.coordinates);
```

8.0.1 gives [74.58,42.87,100]; 9.1.0 and HEAD give [74.58000000000001,42.870000000000005], silently losing the valid altitude. [RFC 7946 §3.1.1](https://datatracker.ietf.org/doc/html/rfc7946#section-3.1.1) defines a third optional altitude. [Upstream change #258](https://github.com/mapbox/supercluster/pull/258) described no public API changes/same output shape; [source](https://github.com/mapbox/supercluster/blob/641713a579c6bdbc5b588ac8a61b1552ccb21311/index.js#L429-L436) reconstructs unclustered points from XY-only slots. Searches all issues/PR states altitude/elevation/coordinates third/Z coordinate/3d/precision point/properties original. #157 requests 3D clustering, not preserving original point altitude; #176/#261 XY precision/boundaries. No exact match found.

**Do not submit automatically:** inherited [Mapbox contribution requirements](https://github.com/mapbox/.github/blob/main/CONTRIBUTING.md) explicitly require contributor has read and agreed to Mapbox Terms of Service/Privacy Policy, GitHub two-factor authentication enabled, and basic project understanding. Account holder's fulfillment of requirements has not been confirmed. General authorization to publish qualifying reports does not certify these conditions. Preserve only research evidence; do not act as though user personally read/agreed, alter account security settings, sign up or otherwise bypass these requirements.
