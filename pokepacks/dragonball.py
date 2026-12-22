"""Haalt Dragon Ball Super Card Game Fusion World-kaarten en TCGplayer-marktprijzen op via tcgcsv.com en schrijft dragonball.json.

Alleen echte boosters (FB.., Manga Boosters SB.. en Story Boosters ST..) met een prijs voor een los pack tellen mee.
Gebruik: python3 dragonball.py [uitvoerbestand]
"""
import datetime, json, re, sys, time, urllib.request

CAT = 80   # Dragon Ball Super Fusion World
BASE = f'https://tcgcsv.com/tcgplayer/{CAT}'
RAR = {'C': 'C', 'UC': 'U', 'R': 'R', 'SR': 'S', 'L': 'L', 'SCR': 'X'}
KLEUR = {'Red': 'R', 'Blue': 'B', 'Green': 'G', 'Yellow': 'Y', 'Black': 'K'}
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
        ab = (g['abbreviation'] or '').strip()
        if not re.fullmatch(r'(FB|SB|ST)\d+', ab) or g['publishedOn'][:10] > today:
            continue
        prods = get(f"/{g['groupId']}/products")
        prices = {}
        for p in get(f"/{g['groupId']}/prices"):
            v = p.get('marketPrice') or p.get('midPrice')
            if v:
                prices.setdefault(p['productId'], {})[p['subTypeName']] = v
        pack = next((prices.get(p['productId'], {}).get('Normal') for p in prods if re.search(r' Booster Pack$', p['name']) and 'Sleeved' not in p['name']), None)
        if not pack:
            continue
        n = 0
        for p in prods:
            ed = {e['name']: e['value'] for e in p.get('extendedData', [])}
            r, pr = RAR.get(ed.get('Rarity')), prices.get(p['productId'], {})
            if not r or not ed.get('Number') or not pr or max(pr.values()) > MAXUSD:
                continue
            tags = re.findall(r'\(([^)]*)\)', p['name'])
            fl = 's' if 'Super Alternate Art' in tags else 'a' if 'Alternate Art' in tags else ''
            if 'Gold' in tags: fl += 'g'
            if (ed.get('CardType') or '') == 'Leader': fl += 'L'
            nm = re.sub(r'\s*\([^)]*\)', '', p['name'])
            nm = re.sub(r'\s+-\s+[A-Z]+\d+-\d+\w*$', '', nm).strip()
            cards.append([p['productId'], nm, round(pr.get('Normal', 0), 2), round(pr.get('Holofoil', 0), 2), r, fl,
                          ed['Number'], ab, KLEUR.get((ed.get('Color') or '').split(';')[0], '')])
            n += 1
        if n:
            nm = re.sub(r'^(FB|SB|ST)\d+:\s*', '', g['name'])
            sets.append({'id': ab, 'name': nm, 'date': g['publishedOn'][:10], 'pack': pack})
    data = {'t': today, 'src': 'tcgcsv.com (TCGplayer-marktprijzen, USD)', 'sets': sets, 'cards': cards}
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
    print(f'{len(sets)} sets, {len(cards)} kaarten -> {out}')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'dragonball.json')
