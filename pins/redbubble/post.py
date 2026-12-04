# Stateless Redbubble -> Pinterest poster. Runs inside the Composio workbench.
# Progress = what is already pinned on the boards (matched by link), so a wiped sandbox never matters.
import json, requests
from concurrent.futures import ThreadPoolExecutor
RAW = 'https://raw.githubusercontent.com/accessoriex1/accessoriex-site/print-files/pins/redbubble/plan_pins.json'

def _unwrap(r):
    d = r.get('data', {}) if isinstance(r, dict) else {}
    if isinstance(d, dict) and 'items' not in d and isinstance(d.get('data'), dict): d = d['data']
    return d

def pinned_links(boards):
    links = set()
    for b in boards:
        bm = None
        for _ in range(20):
            a = {'board_id': b, 'page_size': 250}
            if bm: a['bookmark'] = bm
            r, err = run_composio_tool('PINTEREST_LIST_PINS', a)
            if err: raise RuntimeError(f'list pins failed on board {b}: {err}')
            d = _unwrap(r)
            links.update(it.get('link') for it in d.get('items', []) if it.get('link'))
            bm = d.get('next_cursor') or d.get('bookmark')
            if not bm: break
    return links

def _post(p):
    a = {'board_id': p['b'], 'title': p['t'], 'description': p['d'], 'alt_text': p['a'], 'link': p['l'],
         'media_source': {'source_type': 'image_url', 'url': p['i']}}
    r, err = run_composio_tool('PINTEREST_CREATE_PIN', a)
    pid = _unwrap(r).get('id') if not err else None
    return p['t'], pid, (None if pid else str(err or r)[:300])

def daily(n=60, workers=4):
    plan = requests.get(RAW, timeout=60).json()
    have = pinned_links(sorted({p['b'] for p in plan}))
    todo = [p for p in plan if p['l'] not in have][:n]
    with ThreadPoolExecutor(workers) as ex:
        res = list(ex.map(_post, todo))
    ok = [t for t, pid, e in res if pid]
    bad = [(t, e) for t, pid, e in res if not pid]
    remaining = len([p for p in plan if p['l'] not in have]) - len(ok)
    return {'posted': len(ok), 'failed': bad[:5], 'remaining': remaining, 'of': len(plan)}
