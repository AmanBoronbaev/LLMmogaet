# Third-pass observations withheld from autonomous publication

Two new reproducible findings from agents (not claims of production usage); public issue drafting and posting must honor the maintainers' community boundaries.

## C-007 Python-Markdown

4,264 GitHub stars; Linux/Python 3.12.16, Markdown 3.11.5 (tag 6466bfa472ad4d070445f4e6f4b54dca82a279d1), actual default checkout 448dda53d37dc8ff897bce96a35aeb444cf3fcdc, lxml 6.2.1. Using TOC extension `anchorlink=True` on a Markdown heading containing an external Markdown link emits nested anchor tags (invalid HTML). Independent parser repairs the outer link into an empty link. `permalink=True` works around it with separate sibling links. [TOC contract](https://python-markdown.github.io/extensions/toc/#usage); [HTML anchor model](https://html.spec.whatwg.org/multipage/text-level-semantics.html#the-a-element); [actual source](https://github.com/Python-Markdown/markdown/blob/448dda53d37dc8ff897bce96a35aeb444cf3fcdc/markdown/extensions/toc.py#L335-L345). Searches across all states anchorlink/nested, anchorlink/link/heading, anchorlink title/body/comments, invalid HTML/toc found no direct duplicate. The [AI contributions policy](https://python-markdown.github.io/contributing/#ai-contributions) requires disclosure and forbids autonomous agent publication. No external issue was filed.

## C-008 Gonum

8,467 stars; Linux/amd64 Go 1.27.5, Gonum v0.18.0 and actual fresh default SHA `ddd68788ff33ed6bcf73abae72e73a9399f05684`. `distuv.Laplace{Scale: 1}.Quantile(1e-20)` returns -Inf and its CDF evaluates to zero; mathematical inverse at p=1e-20 equals finite `math.Log(2e-20) = -45.35855...`. Control p=1/8 correct. [Reference inverse formula](https://www.itl.nist.gov/div898/handbook/eda/section3/eda366c.htm). Proposed policy in [PR #2124](https://github.com/gonum/gonum/pull/2124) was closed unmerged; it is not a formal universal AI ban. But the organisation has substantive community discussion [#2069](https://github.com/gonum/gonum/issues/2069) and a maintainer [comment against mass AI-driven contributions](https://github.com/gonum/gonum/pull/2124#issuecomment-6900828331). Keep this independently validated technical case on hold for individual responsible human evaluation; do not include in a campaign of AI submissions.

## Existing duplicates and controls

All other outcomes in screening.csv are kept separate from submitted.csv, including Shapely geometry and CSV/data operations that behaved correctly. In this third pass, exact runtime versions and decisive links are listed in the screening rows; not every rejected hypothesis required a default-branch execution. Mark unknown metadata blank rather than fabricate it.
