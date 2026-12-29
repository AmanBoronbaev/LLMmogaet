# C-012 — SVGO prefixIds disabled still namespaces ID references

**Status:** submitted under protocol v3 scoped authorization. 22,901 stars observed. SVGO 4.1.0 and unmodified default checkout at 8b555c50e2e53be34d99afa1db61c6be5d9d1311 actually executed, Node.js 24.24.0, Linux 6.18.64 x86_64. [Standalone runnable sample](../repros/svgo_prefix_ids_references.mjs).

Expected based on public [plugin parameter descriptions](https://github.com/svg/svgo/blob/8b555c50e2e53be34d99afa1db61c6be5d9d1311/docs/04-plugins/prefixIds.mdx#L11-L19): prefixIds:false and prefixClassNames:true retains original id attributes and corresponding references while namespacing CSS classes. Actual both release and default: original id="paint" and id="p" are retained, class becomes `asset__icon`, but references are rewritten to `href="#asset__p"` and `fill="url(#asset__paint)"`. Neither referenced ID exists. With prefixIds:true, both actual ids plus references are prefixed consistently. [Implementation](https://github.com/svg/svgo/blob/8b555c50e2e53be34d99afa1db61c6be5d9d1311/plugins/prefixIds.js#L198-L253) guards the id attribute but not all reference rewriting. No claim of having rendered an image. Repro uses ordinary non-degenerate SVG.

Search across all issue/PR states prefixIds & false/prefixClassNames/href/url/reference: [#1129](https://github.com/svg/svgo/issues/1129) is the opposite case prefixIds:true and cleanupIDs interaction, [#913](https://github.com/svg/svgo/issues/913) relates to 1.0.4 random prefixes and defs removal (present specimen retains all defs), [#1711](https://github.com/svg/svgo/issues/1711) is gradient removal using default/multipass with prefixClassNames:false. #1746 relates to random prefix functions; PR #907 concerns prefix:false; #908/#1592 concern URL refs generally. No exact match among reviewed results. [Maintainer contribution guide](https://github.com/svg/svgo/blob/8b555c50e2e53be34d99afa1db61c6be5d9d1311/CONTRIBUTING.md) asks for specific bug, version, config and minimal SVG. [Bug template](https://github.com/svg/svgo/blob/main/.github/ISSUE_TEMPLATE/bug_report.md). Specific AI ban or human-only rule not identified in reviewed root/.github/guide. Final issue submission must disclose AI research and account owner's scoped approval, not invent personal reproduction.

## Original draft before submission

**prefixIds with prefixIds: false still rewrites references to unmodified IDs**

**Describe the bug**

When using prefixIds to namespace CSS classes while explicitly retaining SVG IDs, the optimizer retains id attributes but adds the prefix to references to those IDs. Even with only this one plugin, the references become dangling.

**To Reproduce**

```js
import { optimize } from 'svgo';
const svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20"><defs><linearGradient id="paint"><stop stop-color="red"/></linearGradient><path id="p" d="M0 0h10v10z"/></defs><use class="icon" href="#p" fill="url(#paint)"/></svg>';
for (const prefixIds of [false,true]) {
 console.log(prefixIds,optimize(svg,{plugins:[{name:'prefixIds',params:{prefix:'asset',prefixIds,prefixClassNames:true}}]}).data);
}
```

With prefixIds:false, the actual output has `id="paint"`, `id="p"`, and `<use class="asset__icon" href="#asset__p" fill="url(#asset__paint)"/>`. No element has either of the newly referenced IDs. With prefixIds:true the references and actual IDs are both prefixed correctly.

**Expected behavior**

With prefixIds:false only the class should change: `<use class="asset__icon" href="#p" fill="url(#paint)"/>`. The user needs CSS classes scoped without breaking existing fragment/paint-server IDs. The docs distinguish the two flags ([reference](https://github.com/svg/svgo/blob/8b555c50e2e53be34d99afa1db61c6be5d9d1311/docs/04-plugins/prefixIds.mdx#L11-L19)).

**Screenshots**

Not provided; the minimal input and output establish unresolved fragment identifiers, independently of browser rendering.

**Desktop**

- SVGO 4.1.0 and current default branch 8b555c50e2e53be34d99afa1db61c6be5d9d1311.
- Node.js 24.24.0.
- Linux 6.18.64, x86_64.

**Additional context**

This differs from #1129 (prefixIds:true with cleanupIDs) and #1711 (a different pipeline that removes a definition). The reproducer uses only prefixIds with a constant prefix, not a dynamically generated prefix. The [implementation](https://github.com/svg/svgo/blob/8b555c50e2e53be34d99afa1db61c6be5d9d1311/plugins/prefixIds.js#L198-L253) appears to guard id changes but not reference changes.

Disclosure: This standalone example was identified, executed and drafted using OpenAI Astra 6.2 AI assistance, with the account owner's scoped authorization. No claim that the account owner personally ran it or that it came from a production incident. [Study record](https://github.com/AmanBoronbaev/LLMmogaet/blob/study/oss-issues/studies/oss-issues/cards/C-012-svgo-prefix-ids-references.md).


**Verified upstream submission:** [SVGO #2376](https://github.com/svg/svgo/issues/2376), 2026-12-29T21:19:06Z. Author AmanBoronbaev, explicit AI assistance, state open, 0 comments when checked. No maintainer confirmation inferred.
