"""Haalt Japanse Pokémon-boosters en TCGplayer-marktprijzen op via tcgcsv.com en schrijft pokemonjp.json.

TCGCSV staat geen rechtstreekse browserverzoeken toe, dus GitHub draait dit script elke dag
(zie .github/workflows/onepiece.yml) en de app leest het bestand naast index.html.
Gebruik: python3 pokemonjp.py [uitvoerbestand]
"""
import datetime, json, re, sys, time, urllib.request

CAT = 85   # Pokemon Japan
BASE = f'https://tcgcsv.com/tcgplayer/{CAT}'
SETRE = re.compile(r'^(S\d+[a-zA-Z]?|SV\d+[a-zA-Z]?|M\d+[a-zA-Z]?)$', re.I)
# zeldzaamheid -> korte code
RAR = {'Common': 'C', 'Uncommon': 'U', 'Rare': 'R', 'Holo Rare': 'R', 'Rare Holo': 'R', 'Double Rare': 'RR', 'Triple Rare': 'RRR',
       'Art Rare': 'AR', 'Character Rare': 'AR', 'Super Rare': 'SR', 'Character Super Rare': 'SR', 'Mega Attack Rare': 'SR',
       'Special Art Rare': 'SAR', 'Ultra Rare': 'UR', 'Hyper Rare': 'UR', 'Mega Ultra Rare': 'MUR', 'Black White Rare': 'UR',
       'ACE SPEC Rare': 'ACE', 'Shiny Rare': 'S', 'Shiny Super Rare': 'SSR', 'Shiny Ultra Rare': 'SSR', 'Amazing Rare': 'RRR',
       'Radiant Rare': 'RRR', 'Prism Rare': 'RRR', 'Kagayaku': 'RRR', 'ACE Rare': 'ACE', 'Shiny Secret Rare': 'SSR',
       'Pikachu Rare': 'AR', 'Futuristic Rare': 'AR', 'Classic Collection': 'SR', 'Promo': 'R', 'None': 'C'}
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


def tcgdex(code, cn):
    """Reserveplaatje uit TCGdex (open kaartdatabase) als TCGplayer er geen heeft."""
    try:
        req = urllib.request.Request(f'https://api.tcgdex.net/v2/ja/sets/{code}/{cn}', headers={'User-Agent': 'packkist-data/1.0'})
        img = json.load(urllib.request.urlopen(req, timeout=30)).get('image')
        return img + '/low.webp' if img else 0
    except Exception:
        return 0


def main(out):
    today = datetime.date.today().isoformat()
    sets, cards, onbekend = [], [], {}
    for g in sorted(get('/groups'), key=lambda g: g['publishedOn']):
        ab = (g['abbreviation'] or '').strip()
        if not SETRE.match(ab) or g['publishedOn'][:10] > today or g['publishedOn'][:4] < '2020':
            continue
        prods = get(f"/{g['groupId']}/products")
        prices = {}
        for p in get(f"/{g['groupId']}/prices"):
            v = p.get('marketPrice') or p.get('midPrice')
            if v:
                prices.setdefault(p['productId'], {})[p['subTypeName']] = v
        pack = next((prices.get(p['productId'], {}).get('Normal') for p in prods
                     if re.search(r'Booster Pack$', p['name']) and 'Sleeved' not in p['name']), None)
        if not pack:
            continue
        sid = 'J-' + ab
        n = 0
        # TCGplayer heeft niet voor elke variant een foto; leen dan die van dezelfde kaart (zelfde nummer)
        foto = {}
        for p in prods:
            if p.get('imageCount'):
                num = next((e['value'] for e in p.get('extendedData', []) if e['name'] == 'Number'), None)
                if num:
                    foto.setdefault(num.split('/')[0], p['productId'])
        for p in prods:
            ed = {e['name']: e['value'] for e in p.get('extendedData', [])}
            if not ed.get('Number'):
                continue   # verzegelde producten
            pr = prices.get(p['productId'], {})
            if not pr or max(pr.values()) > MAXUSD:
                continue
            pat = re.search(r'\(([^)]*Pattern)\)', p['name'])
            if pat and 'Master Ball' not in pat.group(1):
                continue   # alleen de Master Ball-patronen, de rest is een gewone spiegelkaart
            r0 = ed.get('Rarity') or 'Common'
            r = RAR.get(r0)
            if not r:
                onbekend[r0] = onbekend.get(r0, 0) + 1
                r = 'R'
            fl = 'M' if pat else ''
            nm = re.sub(r'\s*\([^)]*\)', '', p['name'])
            nm = re.sub(r'\s+-\s+\d+/\d+$', '', nm).strip()
            normal, holo = pr.get('Normal', 0), pr.get('Holofoil', 0) or pr.get('Reverse Holofoil', 0)
            cn = ed['Number'].split('/')[0]
            row = [p['productId'], nm, round(normal, 2), round(holo, 2), r, fl, cn, sid]
            if not p.get('imageCount'):
                row.append(foto.get(cn) or tcgdex(ab, cn))   # 0 = geen foto bekend
            cards.append(row)
            n += 1
        if n:
            hc = bool(re.search(r'High Class|Shiny Treasure|Terastal Fest|VSTAR Universe|VMAX Climax|Shiny Star V', g['name']))
            sets.append({'id': sid, 'code': ab, 'name': re.sub(r'^[A-Za-z0-9-]+:\s*', '', g['name']), 'date': g['publishedOn'][:10], 'pack': pack, 'hc': hc})
    data = {'t': today, 'src': 'tcgcsv.com (TCGplayer-marktprijzen, USD)', 'sets': sets, 'cards': cards}
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
    print(f'{len(sets)} sets, {len(cards)} kaarten -> {out}')
    if onbekend:
        print('onbekende zeldzaamheden (als Rare geteld):', onbekend)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'pokemonjp.json')
