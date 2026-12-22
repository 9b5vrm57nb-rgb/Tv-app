"""Haalt Palworld-kaarten en TCGplayer-marktprijzen op via tcgcsv.com en schrijft palworld.json.

TCGCSV staat geen rechtstreekse browserverzoeken toe, dus GitHub draait dit script elke dag
(zie .github/workflows/onepiece.yml) en de app leest het bestand naast index.html.
Alleen echte boosters (BP..) met een prijs voor een los pack tellen mee.
Gebruik: python3 palworld.py [uitvoerbestand]
"""
import datetime, json, re, sys, time, urllib.request

CAT = 91   # Palworld OFFICIAL CARD GAME
BASE = f'https://tcgcsv.com/tcgplayer/{CAT}'
RAR = {'C', 'U', 'R', 'RR', 'SR', 'OSR', 'SP', 'SSP', 'SSS'}
KLEUR = {'Red': 'R', 'Blue': 'B', 'Green': 'G', 'Purple': 'P', 'Colorless': 'N'}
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
        if not re.match(r'^BP\d+$', ab) or g['publishedOn'][:10] > today:
            continue
        prods = get(f"/{g['groupId']}/products")
        prices = {}
        for p in get(f"/{g['groupId']}/prices"):
            v = p.get('marketPrice') or p.get('midPrice')
            if v:
                prices.setdefault(p['productId'], {})[p['subTypeName']] = v
        pack = next((prices.get(p['productId'], {}).get('Normal') for p in prods
                     if re.search(r'Booster Pack$', p['name'])), None)
        if not pack:
            continue
        n = 0
        for p in prods:
            ed = {e['name']: e['value'] for e in p.get('extendedData', [])}
            r = ed.get('Rarity')
            if not ed.get('Number') and re.fullmatch(r'Soul \(SSS\)', p['name']):
                r, ed['Number'] = 'SSS', 'SOUL'   # de Soul-kaart staat in sommige sets als los product
            pr = prices.get(p['productId'], {})
            if r not in RAR or not ed.get('Number') or not pr or max(pr.values()) > MAXUSD:
                continue
            nm = re.sub(r'\s*\([^)]*\)', '', p['name']).strip()
            cn = re.sub(r'^E?BP\d+-', '', ed['Number'])
            cn = re.sub(r'(OSR|SSP|SP|SR)$', '', cn)
            cards.append([p['productId'], nm, round(pr.get('Normal', 0), 2), round(pr.get('Foil', 0), 2), r,
                          KLEUR.get(ed.get('Color'), ''), cn, ab, (ed.get('CardType') or '')[:1]])
            n += 1
        if n:
            sets.append({'id': ab, 'name': re.sub(r'^BP\d+:\s*', '', g['name']), 'date': g['publishedOn'][:10], 'pack': pack})
    data = {'t': today, 'src': 'tcgcsv.com (TCGplayer-marktprijzen, USD)', 'sets': sets, 'cards': cards}
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
    print(f'{len(sets)} sets, {len(cards)} kaarten -> {out}')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'palworld.json')
