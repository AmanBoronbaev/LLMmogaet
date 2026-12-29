# C-022 — markdownify default autolinks turn ordinary relative links into non-links

**Status:** submitted under owner scoped authorization. 2,269 stars observed, active develop HEAD dc6ad25cf1f7f4925b202f141d9de4c464d479c6 (last push 18 Nov 2026). Latest PyPI markdownify 1.2.4 and actual directly imported git HEAD were both executed by independent Astra worker, Python3.12.16, BeautifulSoup4.15.0. [Runnable sample](../repros/markdownify_relative_autolinks.py). Downstream verified with pandoc3.1.11.1 using commonmark input and HTML output.

Actual default: for HTML anchor with href and label both guide.md, output is `<guide.md>`, which a CommonMark renderer reproduces as literal escaped text, not a hyperlink. With autolinks=False output `[guide.md](guide.md)` renders correct anchor. Root-relative href=/docs labelled /docs produces `</docs>` default (an HTML closing tag; label lost). Absolute https://example.org/docs as both href and label renders correctly as an autolink (control). [CommonMark spec](https://spec.commonmark.org/0.31.2/#autolinks) defines valid autolinks as absolute URI or email, not relative paths. [Source](https://github.com/matthewwithanm/python-markdownify/blob/dc6ad25cf1f7f4925b202f141d9de4c464d479c6/markdownify/__init__.py#L448-L453) returns angle bracket syntax if text equals href without verifying autolink eligibility. Documentation README.rst describes autolinks option.

Duplicate and eligibility: searches all issue/PR states autolinks relative, relative URL/path/link, invalid link, autolink, closing tag. #204 malformed HTML unrelated, #29 underscores within absolute URL, #82 truncated Goodreads link labels, #17/#175 whitespace. No exact match. Current repository active, public issue tracker, has_discussions=false, worker inspected issue list and no pinned issue observed. No CONTRIBUTING/AGENTS/AI_POLICY/issue template in actual repo root/.github; .github CI only, owner's .github CONTRIBUTING not found. Additional search AI issue/PR/owner-specific policy returned no applicable rule. No claim of general explicit AI permission; no discovered restriction preventing a disclosed verified standalone reproduction. Recheck if a new policy is shown before actual submission.
 
## Original reviewed draft

**Default autolinks turn relative links with matching text into non-links**

Relative links whose anchor text equals their href become angle-bracket autolinks under the default configuration, but relative paths are not valid CommonMark autolinks. The result loses the hyperlink.

```python
from markdownify import markdownify as md
src = '<a href="guide.md">guide.md</a>'
print(md(src).strip())                   # Actual: <guide.md>
print(md(src, autolinks=False).strip()) # [guide.md](guide.md)
```

With the default output, pandoc (commonmark input → HTML) produces `<p>&lt;guide.md&gt;</p>`, so navigation is lost. With autolinks=False it produces `<p><a href="guide.md">guide.md</a></p>`. For href and text both "/docs", the default produces `</docs>` (a closing tag). Absolute URI controls still produce a working autolink. This is a practical problem for converted technical documentation using relative links to other pages.

Expected: keep a normal Markdown link for relative paths, e.g. `[guide.md](guide.md)`; reserve automatic angle-bracket links for valid [CommonMark autolinks](https://spec.commonmark.org/0.31.2/#autolinks). Reproduced on markdownify 1.2.4 and current develop dc6ad25cf1f7f4925b202f141d9de4c464d479c6, Python3.12.16/BeautifulSoup4.15.0, independent renderer pandoc3.1.11.1.

Disclosure: This standalone reproduction was found, executed, cross-checked and drafted with OpenAI Astra 6.2 AI assistance under authorized account scope, not a claim of a production incident or personal execution. [Research record](https://github.com/AmanBoronbaev/LLMmogaet/blob/study/oss-issues/studies/oss-issues/cards/C-022-markdownify-relative-autolinks.md).


**Verified submission:** [Markdownify #371](https://github.com/matthewwithanm/python-markdownify/issues/371), 2026-12-29T21:51:52Z. Author AmanBoronbaev, explicit AI assistance, open, 0 comments at registration. No maintainer confirmation claimed.
