#!/usr/bin/env python3
"""Stamp every shared asset reference in the root pages with a content hash.

The root pages have no build step, so ui.js, proto.js, cand.css and the rest were
referenced bare. A browser that had the site open before a deploy kept serving its
cached copy of those files afterwards, which during development looked three
separate times like a fix that had not worked. m/build.py already stamps the phone
assets; this does the same for the desktop ones.

The stamp is a hash of the file's bytes, not its mtime: git does not preserve
mtimes, so an mtime stamp would churn on every clone and re-stamp. Re-running this
when nothing changed rewrites nothing.

    python ds/stamp.py          stamp (run before publishing)
    python ds/stamp.py --check  exit 1 if any stamp is stale or missing
"""
import hashlib, glob, io, os, re, sys

ASSET = re.compile(r'(<(?:script\s+src|link\s+rel="stylesheet"\s+href)=")([a-z0-9][a-z0-9./\-]*\.(?:js|css))(?:\?v=[0-9a-f]+)?(")')
# The path class admits / so ds/tokens.css is stamped too; an https URL never
# matches, its colon is outside the class. tokens.css changed for the first time
# on Dec 8 and every page kept serving the cached old copy - the same stale-cache
# bug this script exists for, one directory deeper.

def digest(path):
    # Normalise line endings before hashing. git autocrlf rewrites them on checkout, so
    # hashing raw bytes gave one stamp on Windows and another for the bytes GitHub Pages
    # actually serves, and a fresh one again after every merge.
    with open(path, "rb") as fh:
        body = fh.read().replace(bytes([13, 10]), bytes([10]))
    return hashlib.md5(body).hexdigest()[:8]

def run(check=False):
    cache, changed, stale = {}, [], []
    for page in sorted(glob.glob('*.html')):
        src = io.open(page, encoding='utf-8').read()

        def swap(m):
            target = m.group(2)
            if not os.path.exists(target):
                return m.group(0)          # ds/tokens.css, the hosted copy, anything absolute
            if target not in cache:
                cache[target] = digest(target)
            return '%s%s?v=%s%s' % (m.group(1), target, cache[target], m.group(3))

        out = ASSET.sub(swap, src)
        if out == src:
            continue
        (stale if check else changed).append(page)
        if not check:
            io.open(page, 'w', encoding='utf-8', newline='\n').write(out)

    if check:
        if stale:
            print('[stamp] stale or unstamped: ' + ', '.join(stale))
            return 1
        print('[stamp] OK: every shared asset reference carries its current hash')
        return 0
    print('[stamp] stamped %d pages across %d assets' % (len(changed), len(cache)))
    return 0

sys.exit(run(check='--check' in sys.argv))
