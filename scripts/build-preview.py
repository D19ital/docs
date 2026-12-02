#!/usr/bin/env python3
"""Build both language sites under the fork Pages URL, without production dispatches."""
import json
import os
from pathlib import Path
import re
import subprocess

base = os.environ.get('PREVIEW_BASE_URL', 'https://d19ital.github.io/docs/').rstrip('/') + '/'
work = Path(os.environ['RUNNER_TEMP']) / 'entropy-preview'
work.mkdir(parents=True, exist_ok=True)
config = work / 'preview.json'
config.write_text(json.dumps({'languages': {lang: {'baseURL': base + lang + '/', 'params': {'brandURL': base + lang + '/'}} for lang in ('ru', 'en')}, 'params': {'editURL': {'enable': False}}}))
output = work / 'public'
subprocess.run(['hugo', '--config', f'hugo.yaml,{config}', '--minify', '--destination', str(output), '--cacheDir', str(work / 'hugo-cache'), '--resourceDir', str(work / 'resources')], check=True)
subprocess.run(['node', 'scripts/test-firmware-picker.cjs', str(output)], check=True)
subprocess.run(['node', 'scripts/test-firmware-release-links.cjs'], check=True)
for lang, host in [('ru', 'docs.eh.works'), ('en', 'docs.eh.industries')]:
    root = output / lang
    assert (root / 'software/entropy/index.html').exists(), root
    prefix = '/' + base.split('://', 1)[1].split('/', 1)[1] + lang + '/'
    for page in root.rglob('*.html'):
        text = page.read_text()
        for other_lang, other_host in [('ru', 'docs.eh.works'), ('en', 'docs.eh.industries')]:
            text = text.replace('https://' + other_host + '/', base + other_lang + '/')
        # Authored root-relative links/media need the locale prefix on a project Pages site.
        text = re.sub(r'''\b(href|src|poster)=(['"])(/(?!/)[^'"\s]*)\2''', lambda m: m[0] if m[3].startswith('/docs/') else f'{m[1]}={m[2]}{prefix}{m[3].lstrip("/")}{m[2]}', text)
        text = re.sub(r'''\b(href|src|poster)=(/(?!/)[^\s>]+)''', lambda m: m[0] if m[2].startswith('/docs/') else f'{m[1]}={prefix}{m[2].lstrip("/")}', text)
        page.write_text(text)
    (root / 'robots.txt').write_text('User-agent: *\nDisallow: /\n')
(output / 'index.html').write_text('<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex"><title>Entropy documentation preview</title><h1>Entropy 0.7 — documentation preview</h1><p><a href="ru/software/entropy/">Русский</a> · <a href="en/software/entropy/">English</a></p>')
# Never publish a custom-domain declaration from upstream.
for cname in output.rglob('CNAME'):
    cname.unlink()
print(f'Preview output: {output}')
