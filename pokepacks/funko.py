"""Haalt Funko Pop!-figuren op via tcgcsv.com (TCGplayer-catalogus) en schrijft funko.json.

TCGplayer heeft voor de meeste Pops geen actuele marktprijs. Een Pop met een betrouwbare prijs krijgt die prijs;
voor de rest schat het script de waarde op basis van zeldzaamheid (standard, exclusive, limited, chase) en uitvoering
(glow, flocked, metallic, bobble-head, groot formaat). Die kaarten krijgen vlag 'e'.
Gebruik: python3 funko.py [uitvoerbestand]
"""
import datetime, json, re, sys, time, urllib.request

BASE = 'https://tcgcsv.com/tcgplayer/29'
# genre -> mystery box
BOX = {'Movies': 'FILM', 'Television': 'TV', 'Games': 'GAME', '8-Bit': 'GAME', 'Animation': 'ANIME', 'Disney': 'DIS', 'Marvel': 'MARV',
       'Heroes': 'HERO', 'Comics': 'HERO', 'Star Wars': 'SW', 'Harry Potter': 'HP', 'Game of Thrones': 'GOT',
       'NFL': 'SPORT', 'NHL': 'SPORT', 'NBA': 'SPORT', 'MLB': 'SPORT', 'Football': 'SPORT', 'WWE': 'SPORT', 'Wrestling': 'SPORT',
       'Rocks': 'ROCK', 'Ad Icons': 'ICON', 'Funko': 'ICON', 'Rides': 'ICON', 'Books': 'ICON', 'Pets': 'ICON'}
NAMES = {'FILM': 'Film', 'TV': 'Televisie', 'GAME': 'Games', 'ANIME': 'Animatie & Anime', 'DIS': 'Disney', 'MARV': 'Marvel',
         'HERO': 'DC & Comics', 'SW': 'Star Wars', 'HP': 'Harry Potter', 'GOT': 'Game of Thrones', 'SPORT': 'Sport',
         'ROCK': 'Muziek', 'ICON': 'Iconen & Rides'}
# zeldzaamheid -> [code, geschatte waarde in USD]
RAR = {'Standard': ['S', 12], 'Exclusive': ['E', 22], 'Specialty Series': ['P', 20], 'Limited Edition': ['L', 28],
       'Chase': ['C', 45], 'Limited Edition Chase': ['LC', 55]}
MAXUSD = 600


def get(path):
    for poging in range(4):
        try:
            req = urllib.request.Request(BASE + path, headers={'User-Agent': 'packkist-data/1.0'})
            with urllib.request.urlopen(req, timeout=90) as r:
                return json.load(r).get('results', [])
        except Exception:
            if poging == 3:
                raise
            time.sleep(2 + poging * 3)


def main(out):
    cards, cnt = [], {}
    for g in get('/groups'):
        prods = get(f"/{g['groupId']}/products")
        prices = {}
        for p in get(f"/{g['groupId']}/prices"):
            v = p.get('marketPrice') or p.get('midPrice')
            if v:
                prices[p['productId']] = v
        for p in prods:
            ed = {e['name']: e['value'] for e in p.get('extendedData', [])}
            box = BOX.get(ed.get('Genre'))
            if not box or not p.get('imageCount') or re.search(r'\bDIY\b', p['name'], re.I):
                continue
            code, est = RAR.get(ed.get('Rarity'), RAR['Standard'])
            nm, tr = p['name'], (ed.get('Treatment') or '') + ' ' + p['name']
            fl = ''
            if re.search(r'Bobble', nm): fl += 'b'
            if re.search(r'Glow', tr): fl += 'g'
            if re.search(r'Flocked', tr): fl += 'f'
            if re.search(r'Metallic|Glitter|Pearlescent|Translucent', tr): fl += 'm'
            if re.search(r'Exclusive', nm) or ed.get('Printing'): fl += 'x'
            mult = 1.3 if re.search('[gfm]', fl) else 1
            if re.search(r'10["\s-]*inch|Jumbo|Super Sized|18["\s-]*inch', nm, re.I): mult *= 2.5
            elif re.search(r'Deluxe|Rides|Town|Moment|2-pack|3-pack|4-pack', nm, re.I): mult *= 1.8
            est = round(est * mult, 2)
            real = prices.get(p['productId'])
            # een losse vraagprijs kan absurd zijn: alleen gebruiken als ze in de buurt van de schatting ligt
            if real and real <= MAXUSD and est / 3 <= real <= est * 8:
                usd = round(real, 2)
            else:
                usd, fl = est, fl + 'e'
            name = re.sub(r'\s*\((Bobble-Head|[^)]*Exclusive|Limited Edition( Chase)?|Chase|Specialty Series|\d{4})\)', '', nm).strip()
            cards.append([p['productId'], name, usd, code, box, fl, ed.get('Number') or ''])
            cnt[box] = cnt.get(box, 0) + 1
    sets = [{'id': k, 'name': NAMES[k], 'n': cnt[k]} for k in NAMES if cnt.get(k)]
    data = {'t': datetime.date.today().isoformat(), 'src': 'tcgcsv.com (TCGplayer-catalogus)', 'sets': sets, 'cards': cards}
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
    print(f'{len(sets)} boxen, {len(cards)} figuren ({sum(1 for c in cards if "e" not in c[5])} met marktprijs) -> {out}')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'funko.json')
