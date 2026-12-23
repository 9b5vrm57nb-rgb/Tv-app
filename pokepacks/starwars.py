"""Haalt Star Wars-kaarten en TCGplayer-marktprijzen op via tcgcsv.com en schrijft starwars.json.

Twee kaartspellen: Star Wars: Unlimited (categorie 79) en Star Wars: Destiny (categorie 26, 2016-2019).
Star Wars Miniatures staat ook op TCGCSV, maar heeft geen prijzen. Alleen sets met een echt boosterpack tellen mee.
Gebruik: python3 starwars.py [uitvoerbestand]
"""
import datetime, json, re, sys, time, unicodedata, urllib.request

RAR = {'Common': 'C', 'Uncommon': 'U', 'Rare': 'R', 'Legendary': 'L'}
ASP = {'Vigilance': 'V', 'Command': 'C', 'Aggression': 'A', 'Cunning': 'K', 'Villainy': 'D', 'Heroism': 'H'}
KLEUR = {'Red': 'R', 'Blue': 'B', 'Yellow': 'Y', 'Gray': 'G', 'Grey': 'G'}
MAXUSD = 25000


def get(cat, path):
    for poging in range(4):
        try:
            req = urllib.request.Request(f'https://tcgcsv.com/tcgplayer/{cat}' + path, headers={'User-Agent': 'packkist-data/1.0'})
            with urllib.request.urlopen(req, timeout=90) as r:
                return json.load(r).get('results', [])
        except Exception:
            if poging == 3:
                raise
            time.sleep(2 + poging * 3)


def prijzen(cat, gid):
    out = {}
    for p in get(cat, f'/{gid}/prices'):
        v = p.get('marketPrice') or p.get('midPrice')
        if v:
            out.setdefault(p['productId'], {})[p['subTypeName']] = v
    return out


def kaal(t):
    return re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD', t.lower()).encode('ascii', 'ignore').decode())


SWDB = 'https://swdb.coruscant-initiative.org/api/public'


def swdb_fotos():
    """Destiny-plaatjes van de community-database (TCGplayer mist er een deel). Sleutel: (setnaam, nummer)."""
    fotos = {}
    try:
        req = lambda u: json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'packkist-data/1.0'}), timeout=90))
        for st in req(SWDB + '/sets/'):
            for c in req(f"{SWDB}/cards/{st['code']}"):
                if c.get('imagesrc'):
                    fotos[(st['name'].lower(), str(c['position']))] = (c['name'].lower(), c['imagesrc'])
    except Exception as e:
        print('Destiny-plaatjes niet bereikbaar:', e)
    return fotos


def main(out):
    today = datetime.date.today().isoformat()
    sets, cards = [], []
    # ---- Star Wars: Unlimited ----
    for g in sorted(get(79, '/groups'), key=lambda g: g['publishedOn']):
        ab = (g['abbreviation'] or '').strip()
        if not re.fullmatch(r'[A-Z]{3}', ab) or g['publishedOn'][:10] > today:
            continue
        prods, prices = get(79, f"/{g['groupId']}/products"), prijzen(79, g['groupId'])
        pack = next((prices.get(p['productId'], {}).get('Normal') for p in prods
                     if re.fullmatch(r'.+ - Booster Pack', p['name']) and 'Carbonite' not in p['name']), None)
        if not pack:
            continue
        n = 0
        for p in prods:
            ed = {e['name']: e['value'] for e in p.get('extendedData', [])}
            r, pr = RAR.get(ed.get('Rarity')), prices.get(p['productId'], {})
            tags = re.findall(r'\(([^)]*)\)', p['name'])
            if not r or not pr or max(pr.values()) > MAXUSD or any(re.search(r'Prestige|Serialized|Exclusive|Oversized', t) for t in tags):
                continue
            fl = ''
            if any(t.startswith('Hyperspace') for t in tags): fl += 'h'
            if 'Hyperspace Foil' in tags: fl += 'f'
            if 'Showcase' in tags: fl += 's'
            typ = ed.get('CardType') or ''
            tl = 'L' if typ == 'Leader' else 'B' if typ == 'Base' else 'T' if typ == 'Token' else ''
            if tl == 'T':
                continue
            asp = ''.join(ASP.get(a.strip(), '') for a in re.split(r'[;,]', ed.get('Aspect') or ''))
            nm = re.sub(r'\s*\([^)]*\)', '', p['name']).strip()
            cards.append([p['productId'], nm, round(pr.get('Normal', 0), 2), round(pr.get('Foil', 0), 2), r, fl + tl,
                          (ed.get('Number') or '').split('/')[0], ab, asp])
            n += 1
        if n:
            sets.append({'id': ab, 'name': g['name'], 'date': g['publishedOn'][:10], 'pack': pack, 'line': 'u'})
    # ---- Star Wars: Destiny ----
    fotos = swdb_fotos()
    zonder = gevonden = 0
    for g in sorted(get(26, '/groups'), key=lambda g: g['publishedOn']):
        ab = (g['abbreviation'] or '').strip()
        prods, prices = get(26, f"/{g['groupId']}/products"), prijzen(26, g['groupId'])
        pack = next((prices.get(p['productId'], {}).get('Normal') for p in prods if re.search(r'Booster Pack$', p['name'])), None)
        box = next((prices.get(p['productId'], {}).get('Normal') for p in prods if re.search(r'Booster Box$', p['name'])), None)
        pack = pack or (box and round(box / 36 * 1.25, 2))   # geen los pack: afleiden van de box (36 packs)
        if not pack:
            continue
        sid, n = 'D-' + ab, 0
        for p in prods:
            ed = {e['name']: e['value'] for e in p.get('extendedData', [])}
            r, pr = RAR.get(ed.get('Rarity')), prices.get(p['productId'], {})
            if not r or 'Card Only' in p['name'] or not ed.get('Number'):
                continue
            v = pr.get('Card and Die') or pr.get('Normal')
            if not v or v > MAXUSD:
                continue
            nm = re.sub(r'\s*\([^)]*\)', '', p['name']).strip()
            row = [p['productId'], nm, round(v, 2), 0, r, 'd' if ed.get('Die') else '', ed['Number'], sid, KLEUR.get(ed.get('Color'), '')]
            if not p.get('imageCount'):
                zonder += 1
                f = fotos.get((g['name'].lower(), str(int(ed['Number'])) if ed['Number'].isdigit() else ed['Number']))
                if f and kaal(f[0]) in kaal(nm):
                    row.append(f[1])
                    gevonden += 1
            cards.append(row)
            n += 1
        if n > 20:
            sets.append({'id': sid, 'name': g['name'], 'date': g['publishedOn'][:10], 'pack': pack, 'line': 'd'})
        else:
            cards = [c for c in cards if c[7] != sid]
    print(f'Destiny zonder TCGplayer-foto: {zonder}, waarvan {gevonden} met foto uit de community-database')
    data = {'t': today, 'src': 'tcgcsv.com (TCGplayer-marktprijzen, USD)', 'sets': sets, 'cards': cards}
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
    print(f'{len(sets)} sets, {len(cards)} kaarten -> {out}')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'starwars.json')
