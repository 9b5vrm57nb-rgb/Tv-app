"""Haalt Riftbound-kaarten en TCGplayer-marktprijzen op via tcgcsv.com en schrijft riftbound.json.

TCGCSV staat geen rechtstreekse browserverzoeken toe, dus GitHub draait dit script elke dag
(zie .github/workflows/onepiece.yml) en de app leest het bestand naast index.html.
Gebruik: python3 riftbound.py [uitvoerbestand]
"""
import datetime, json, re, sys, time, urllib.request

CAT = 89   # Riftbound: League of Legends Trading Card Game
BASE = f'https://tcgcsv.com/tcgplayer/{CAT}'
PROMO = {'PR', 'OPP', 'JDG'}
RAR = {'Common': 'C', 'Uncommon': 'U', 'Rare': 'R', 'Epic': 'E', 'Showcase': 'S', 'Promo': 'P'}
DOM = {'Fury': 'F', 'Calm': 'K', 'Mind': 'M', 'Body': 'B', 'Chaos': 'X', 'Order': 'O'}
MAXUSD = 25000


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
    sets, cards = [], []
    for g in sorted(get('/groups'), key=lambda g: g['publishedOn']):
        ab = g['abbreviation']
        if g['publishedOn'][:10] > today:
            continue
        promo = ab in PROMO
        prods = get(f"/{g['groupId']}/products")
        prices = {}
        for p in get(f"/{g['groupId']}/prices"):
            v = p.get('marketPrice') or p.get('midPrice')
            if v:
                prices.setdefault(p['productId'], {})[p['subTypeName']] = v
        pack = next((prices.get(p['productId'], {}).get('Normal') for p in prods
                     if re.search(r' - Booster Pack$', p['name'])), None)
        if not pack and not promo:
            continue
        sid = 'RB-PR' if promo else ab
        n = 0
        for p in prods:
            ed = {e['name']: e['value'] for e in p.get('extendedData', [])}
            r, typ = RAR.get(ed.get('Rarity')), ed.get('Card Type') or ''
            pr = prices.get(p['productId'], {})
            if not r or 'Token' in typ or not pr or max(pr.values()) > MAXUSD:
                continue
            tags = re.findall(r'\(([^)]*)\)', p['name'])
            fl = ''
            if 'Alternate Art' in tags: fl += 'a'
            if 'Overnumbered' in tags: fl += 'o'
            if 'Signature' in tags: fl += 'g'
            if typ == 'Legend': fl += 'L'
            if 'Champion' in typ: fl += 'c'
            if typ == 'Rune': fl += 'r'
            if promo: fl += 'p'
            dom = ''.join(DOM.get(d, '') for d in (ed.get('Domain') or '').split(';'))
            nm = re.sub(r'\s*\([^)]*\)', '', p['name']).strip()
            cards.append([p['productId'], nm, round(pr.get('Normal', 0), 2), round(pr.get('Foil', 0), 2), r, fl,
                          (ed.get('Number') or '').split('/')[0], sid, dom])
            n += 1
        if n and not promo:
            sets.append({'id': ab, 'name': g['name'], 'date': g['publishedOn'][:10], 'pack': pack})
    data = {'t': today, 'src': 'tcgcsv.com (TCGplayer-marktprijzen, USD)', 'sets': sets, 'cards': cards}
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
    print(f'{len(sets)} sets, {len(cards)} kaarten -> {out}')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'riftbound.json')
