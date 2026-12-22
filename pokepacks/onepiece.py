#!/usr/bin/env python3
"""Haalt One Piece-kaarten en TCGplayer-marktprijzen op via tcgcsv.com en schrijft onepiece.json.

TCGCSV staat geen rechtstreekse browserverzoeken toe, dus GitHub draait dit script elke dag
(zie .github/workflows/onepiece.yml) en de app leest het bestand naast index.html.
Gebruik: python3 onepiece.py [uitvoerbestand]
"""
import datetime, json, re, sys, time, urllib.request

CAT = 68   # One Piece Card Game
BASE = f'https://tcgcsv.com/tcgplayer/{CAT}'
SKIP = re.compile(r'Box Topper|Pre-Release|Signature|Serial|Judge|Winner|Double Pack|Release Event|Tournament|Promo Pack|Jolly Roger Foil|Full Art DON|Champion|Regional|Finalist|Treasure Cup|Coliseum|Online|Store|Celebration|Event|Prize|Top \d', re.I)
MAXUSD = 25000   # prijskaarten en unieke exemplaren buiten beschouwing
YONKO = re.compile(r'Shanks|Kaido|Charlotte\.?Linlin|Edward\.?Newgate|Marshall\.D\.Teach|Monkey\.D\.Luffy|Buggy')


def get(path):
    for poging in range(4):
        try:
            req = urllib.request.Request(BASE + path, headers={'User-Agent': 'packkist-data/1.0'})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r).get('results', [])
        except Exception:
            if poging == 3:
                raise
            time.sleep(2 + poging * 3)


def main(out):
    today = datetime.date.today().isoformat()
    groups = get('/groups')
    sets, cards = [], []
    for g in sorted(groups, key=lambda g: g['publishedOn']):
        ab, name = g['abbreviation'], g['name']
        if g['publishedOn'][:10] > today:
            continue
        booster = re.match(r'^(OP\d\d(-EB\d\d)?|EB\d\d|PRB\d\d)$', ab) and 'Release Event' not in name
        promo = ab == 'OP-PR'
        if not booster and not promo:
            continue
        prods = get(f"/{g['groupId']}/products")
        prices = {}
        for p in get(f"/{g['groupId']}/prices"):
            v = p.get('marketPrice') or p.get('midPrice')
            if v:
                prices[p['productId']] = max(prices.get(p['productId'], 0), v)
        sid = ab.replace('-EB04', '')
        pack = None
        n = 0
        for p in prods:
            ed = {e['name']: e['value'] for e in p.get('extendedData', [])}
            r = ed.get('Rarity')
            if not r:
                if re.search(r'Booster Pack$', p['name']) and 'Sleeved' not in p['name']:
                    pack = prices.get(p['productId'])
                continue
            if r in ('DON!!',) or SKIP.search(p['name']) or p['productId'] not in prices or prices[p['productId']] > MAXUSD:
                continue
            tags = [t for t in re.findall(r'\(([^)]*)\)', p['name']) if not t.isdigit()]
            fl = ''
            if any(t in ('Parallel', 'Alternate Art') for t in tags): fl += 'a'
            if 'Manga' in tags or any(re.search(r'Super Alternate|Gold|Silver', t) for t in tags): fl += 'm'
            if 'SP' in tags or (not promo and any(t not in ('Parallel', 'Alternate Art', 'Manga', 'SP', 'TR') and not re.search(r'Super Alternate|Gold|Silver', t) for t in tags)): fl += 's'
            if r == 'TR' or 'TR' in tags: fl += 't'
            if YONKO.search(p['name']): fl += 'y'
            if 'Luffy' in p['name']: fl += 'f'
            if promo: fl += 'p'
            nm = re.sub(r'\s*\([^)]*\)', '', p['name']).strip()
            cards.append([p['productId'], nm, round(prices[p['productId']], 2), r, fl, ed.get('Number', ''), sid])
            n += 1
        if booster and n:
            sets.append({'id': sid, 'name': re.sub(r'^[A-Z0-9-]+:\s*', '', name), 'date': g['publishedOn'][:10], 'pack': pack})
    data = {'t': today, 'src': 'tcgcsv.com (TCGplayer-marktprijzen, USD)', 'sets': sets, 'cards': cards}
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
    print(f'{len(sets)} sets, {len(cards)} kaarten -> {out}')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'onepiece.json')
