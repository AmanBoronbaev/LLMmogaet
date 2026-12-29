from markdownify import markdownify as md
for src in ['<a href="guide.md">guide.md</a>','<a href="/docs">/docs</a>','<a href="https://example.org/docs">https://example.org/docs</a>']:
    print('default:', md(src).strip())
    print('autolinks=False:', md(src,autolinks=False).strip())
