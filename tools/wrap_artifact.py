"""Turn a claude.ai artifact export into a standalone HTML page.

usage: python3 tools/wrap_artifact.py <artifact.html> <out/index.html> [--description TEXT]

The input is either the artifact's download (a one-line <!doctype html>...<body> skeleton, then the
page, then </body></html>) or the bare page fragment. Everything before the first <nav>, <main>,
<header>, <div> or <article> tag goes into <head>; the rest becomes <body>. The skeleton's small
style reset is kept, because the page assumes it.
"""
import argparse
import re

RESET = ('<style>:root{color-scheme:light;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);'
         'padding-bottom:env(safe-area-inset-bottom,0px)}html{scroll-padding-top:env(safe-area-inset-top,0px)}'
         'body{margin:0;padding:0;font:14px -apple-system,BlinkMacSystemFont,sans-serif;background:#fff;color:#000}'
         'img{max-width:100%}[hidden]:not([hidden=until-found i]){display:none!important}</style>')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src')
    ap.add_argument('out')
    ap.add_argument('--description', default='')
    a = ap.parse_args()

    s = open(a.src, encoding='utf-8').read()
    reset = RESET
    first, _, rest = s.partition('\n')
    if first.lower().startswith('<!doctype html>') and '<body>' in first:
        m = re.search(r'<style>.*?</style>', first)
        reset = m.group(0) if m else RESET
        s = rest.rstrip()
        if s.endswith('</body></html>'):
            s = s[:-len('</body></html>')]
    m = re.search(r'^<(nav|main|header|div|article)\b', s, flags=re.M)
    if not m:
        raise SystemExit('could not find where the page body starts')
    head, body = s[:m.start()], s[m.start():]
    head = re.sub(r'<meta name="claude:[^"]*"[^>]*>\n?', '', head)

    meta = f'<meta name="description" content="{a.description}">\n' if a.description else ''
    doc = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
           '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
           f'{meta}{reset}\n{head.rstrip()}\n</head>\n<body>\n{body.rstrip()}\n</body>\n</html>\n')
    open(a.out, 'w', encoding='utf-8').write(doc)
    print(f'wrote {a.out} ({len(doc):,} bytes)')


if __name__ == '__main__':
    main()
