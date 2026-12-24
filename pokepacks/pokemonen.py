"""Haalt alle Engelse Pokémon-sets met een los boosterpack, plus tins en Elite Trainer Boxes, op via tcgcsv.com.

Schrijft pokemonen.json met:
  sets      sets met een los boosterpack (die nog niet via de Pokémon TCG API in de app zitten)
  cards     [productId, naam, prijs, reverse-prijs, tier, vlaggen, nummer, setId(, reservefoto)]
  promos    [productId, naam, prijs, nummer]  promo-kaarten die in een tin of ETB zitten
  products  tins en ETB's: aantal boosters, uit welke sets, en welke promo-kaart(en)
Gebruik: python3 pokemonen.py [uitvoerbestand]
"""
import bisect, concurrent.futures, datetime, json, re, sys, time, urllib.request

BASE = 'https://tcgcsv.com/tcgplayer/3'
MAXUSD = 60000
# deze sets zitten al in de app via de Pokémon TCG API (Cardmarket-prijzen)
HAVE = {'SVI': 'sv1', 'PAL': 'sv2', 'OBF': 'sv3', 'MEG': 'me1', 'SSP': 'sv8', 'DRI': 'sv10', 'SFA': 'sv6pt5', 'MEW': 'sv3pt5',
        'PAF': 'sv4pt5', 'CRZ': 'swsh12pt5', 'SHF': 'swsh45', 'PRE': 'sv8pt5', 'EVS': 'swsh7', 'HIF': 'sm115'}
TIER = {'Common': 'C', 'Uncommon': 'U', 'Rare': 'R', 'Holo Rare': 'H',
        'Double Rare': 'D', 'Rare BREAK': 'D', 'Radiant Rare': 'D', 'Prism Rare': 'D', 'Amazing Rare': 'D', 'Pikachu Rare': 'D',
        'Rare Ace': 'D', 'Black White Rare': 'HR', 'RGB Rare': 'D', 'Futuristic Rare': 'D',
        'Ultra Rare': 'UR', 'Mega Attack Rare': 'UR', 'Illustration Rare': 'IR', 'Special Illustration Rare': 'SIR',
        'Secret Rare': 'HR', 'Hyper Rare': 'HR', 'Rainbow Rare': 'HR', 'Mega Hyper Rare': 'HR',
        'Shiny Rare': 'S', 'Shiny Holo Rare': 'S', 'Shiny Ultra Rare': 'SU', 'ACE SPEC Rare': 'ACE'}
NUM = {'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9, 'ten': 10, 'eleven': 11, 'twelve': 12}
WEG = re.compile(r'Case|Code Card|Set of|Bundle|Sam.s|Costco|Display|International|Walmart|Target|GameStop|Best Buy|Toys|'
                 r'Empty|Sleeves|Binder|Portfolio|Deck Box|\bLot\b|\d+x\b', re.I)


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


def tcgdex(path):
    req = urllib.request.Request('https://api.tcgdex.net/v2/en' + path, headers={'User-Agent': 'packkist-data/1.0'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def prijzen(gid):
    out = {}
    for p in get(f'/{gid}/prices'):
        v = p.get('marketPrice') or p.get('midPrice')
        if v:
            out.setdefault(p['productId'], {})[p['subTypeName']] = v
    return out


def tekst(p):
    ed = {e['name']: e['value'] for e in p.get('extendedData', [])}
    return ed, re.sub(r'<[^>]+>', ' ', ed.get('CardText', '') or ed.get('Description', '') or '')


def aantal(t, standaard):
    m = re.search(r'\b(\d+|' + '|'.join(NUM) + r')\s+(?:Pok[eé]mon\s+)?(?:TCG\s+)?(?:Pok[eé]mon\s+)?booster packs?', t, re.I)
    if not m:
        return standaard
    w = m.group(1).lower()
    return int(w) if w.isdigit() else NUM[w]


def kaal(n):
    n = re.sub(r'\s*\([^)]*\)|\s+-\s+.*$', '', n)
    return re.sub(r'[^a-z0-9]', '', n.lower()) + ('#EX' if re.search(r'\bEX\b', n) else '')   # oude EX-kaarten niet verwarren met nieuwe ex


def main(out):
    today = datetime.date.today().isoformat()
    groups = sorted(get('/groups'), key=lambda g: g['publishedOn'])
    sets, cards, setdate, setpid, alle, fotos = [], [], {}, [], {}, {}
    promo_groups, misc = [], []
    for g in groups:
        if g['publishedOn'][:10] > today:
            continue
        naam = g['name']
        if re.search(r'Promo', naam):
            promo_groups.append(g)
            continue
        prods, pr = get(f"/{g['groupId']}/products"), prijzen(g['groupId'])
        pack = next((p for p in prods if re.search(r'Booster Pack$', p['name']) and 'Sleeved' not in p['name']
                     and pr.get(p['productId'])), None)
        alle[g['groupId']] = (g, prods, pr)
        ab = (g.get('abbreviation') or '').strip()
        nkaart = sum(1 for p in prods if any(e['name'] == 'Number' for e in p.get('extendedData', [])))
        if not pack or nkaart <= 30 or ab == 'MCAP':
            misc.append(g['groupId'])
            continue
        sid = HAVE.get(ab) or 'E-' + ab
        setdate[sid] = g['publishedOn'][:10]
        setpid.append((pack['productId'], g['publishedOn'][:10]))
        alle[g['groupId']] = (g, prods, pr, sid)
        if ab in HAVE:
            continue
        n = 0
        foto = fotos[sid] = {}   # TCGplayer heeft niet voor elke variant een foto: leen die van dezelfde kaart (zelfde nummer)
        for p in prods:
            num = next((e['value'] for e in p.get('extendedData', []) if e['name'] == 'Number'), None)
            if num and p.get('imageCount'):
                foto.setdefault(num.split('/')[0], p['productId'])
        for p in prods:
            ed, _ = tekst(p)
            if not ed.get('Number'):
                continue
            t = TIER.get(ed.get('Rarity'))
            if not t:
                continue   # promo's en onbekende zeldzaamheden niet in de packs
            pat = re.search(r'\(([^)]*Pattern)\)', p['name'])
            if pat and 'Master Ball' not in pat.group(1):
                continue
            if re.search(r'Staff|Prerelease|Stamp', p['name']):
                continue
            q = pr.get(p['productId'], {})
            gewoon = q.get('Normal') or q.get('Holofoil') or q.get('Unlimited Holofoil') or q.get('Unlimited') or q.get('1st Edition Holofoil') or q.get('1st Edition')
            rev = q.get('Reverse Holofoil', 0)
            if not (gewoon or rev) or max(gewoon or 0, rev) > MAXUSD:
                continue
            nm = re.sub(r'\s*\([^)]*\)', '', p['name'])
            nm = re.sub(r'\s+-\s+[\w/-]+$', '', nm).strip()
            row = [p['productId'], nm, round(gewoon or 0, 2), round(rev, 2), t, 'M' if pat else '', ed['Number'].split('/')[0], sid]
            if not p.get('imageCount'):
                alt = foto.get(row[6])
                row.append(alt if alt and alt != p['productId'] else 0)
            cards.append(row)
            n += 1
        if n:
            sets.append({'id': sid, 'code': ab, 'name': re.sub(r'^(SV|SWSH|ME|SM)\d*:\s*|^(SM|XY) - |^SWSH:\s*|^SV:\s*|^ME:\s*', '', naam),
                         'date': g['publishedOn'][:10], 'pack': round(pr[pack['productId']].get('Normal') or max(pr[pack['productId']].values()), 2)})
    # productId -> datum (benadering via de boosterpacks van elke set)
    setpid.sort()
    pids = [x[0] for x in setpid]

    def datum(pid):
        k = bisect.bisect_right(pids, pid)
        return setpid[max(0, k - 1)][1] if k else setpid[0][1]

    # promo-kaarten
    promo = {}
    for g in promo_groups:
        pr = prijzen(g['groupId'])
        for p in get(f"/{g['groupId']}/products"):
            q = pr.get(p['productId'], {})
            v = q.get('Holofoil') or q.get('Normal') or (max(q.values()) if q else 0)
            if v and p.get('imageCount'):
                ed, _ = tekst(p)
                promo.setdefault(kaal(p['name']), []).append((p['productId'], re.sub(r'\s+-\s+[\w/-]+$', '', re.sub(r'\s*\([^)]*\)', '', p['name'])).strip(), round(v, 2), ed.get('Number', '')))
    gebruikt = {}

    def zoek_promo(naam, pid):
        kand = promo.get(kaal(naam), [])
        if not kand:
            return None
        best = min(kand, key=lambda c: abs(c[0] - pid))   # de versie die rond dezelfde tijd uitkwam
        if abs(best[0] - pid) > 120000:
            return None   # jaren verschil: niet dezelfde promo
        gebruikt[best[0]] = best
        return best[0]

    sid_sets = {s['id'] for s in sets} | set(HAVE.values())
    chrono = sorted(setdate.items(), key=lambda x: x[1])
    products = []
    for gid, val in alle.items():
        g, prods, pr = val[0], val[1], val[2]
        eigen = val[3] if len(val) > 3 else None
        for p in prods:
            nm = p['name']
            soort = ('etb' if re.search(r'Elite Trainer Box', nm) else 'mini' if re.search(r'Mini Tin', nm) else 'tin' if re.search(r'\bTin\b', nm)
                     else 'bbox' if re.search(r'Booster Box$', nm) and not re.search(r'Half|Mini|Enhanced|Pokemon Center', nm) else 'prem' if re.search(r'Premium Collection', nm) else 'box' if re.search(r'\b(?:ex|EX|GX|V|VMAX|VSTAR)\s+(?:Collection\s+)?Box\b', nm) else None)
            if not soort or WEG.search(nm) or not p.get('imageCount'):
                continue
            q = pr.get(p['productId'], {})
            v = q.get('Normal') or (max(q.values()) if q else 0)
            if not v or v > (25000 if soort == 'bbox' else 1500):
                continue
            ed, t = tekst(p)
            if ed.get('Number'):
                continue
            n = aantal(t, {'etb': 9, 'tin': 4, 'mini': 2, 'prem': 6, 'box': 4, 'bbox': 36}[soort])
            if soort == 'bbox' and not 18 <= n <= 36:
                n = 36
            if not 1 <= n <= 36:
                continue
            d = g['publishedOn'][:10] if eigen else datum(p['productId'])
            if eigen and eigen in sid_sets:
                bron = [eigen]
            else:
                bron = [s for s, sd in chrono if s in sid_sets and sd <= d][-4:]
            if not bron:
                continue
            namen, keus = [], None
            m = re.search(r'\[([^\]]+)\]', nm) or re.search(r'\((?!Retail|Exclusive|International|Q\d)([^)]+)\)', nm)
            if m and soort != 'mini':
                keus = m.group(1)
                namen.append(keus)
            for m in re.finditer(r'promo cards?\s+(?:each\s+)?featuring\s+([^•\n]+?)(?:\s*•|\s{2,}|\.|$)', t, re.I):
                namen += [x.strip() for x in re.split(r',\s*(?:and\s+)?|\s+and\s+|\s+or\s+', m.group(1)) if x.strip()]
            if not namen and soort in ('prem', 'box'):   # beschrijving noemt de promo niet: haal de namen uit de productnaam
                kern = re.sub(r'^.*?(?:Collection|Celebration|Heroes|Fates|Evolutions|Rivals)\s+(?=\S+\s+(?:ex|EX|V|GX|VMAX|VSTAR)\b)', '', nm)
                kern = re.sub(r'\s*(?:Ultra-)?Premium Collection.*$|\s*(?:Collection\s+)?Box.*$|\s*\[.*$', '', kern)
                namen += [x.strip() for x in re.split(r'\s*&\s*|\s+and\s+', kern) if re.search(r'\b(?:ex|EX|V|GX|VMAX|VSTAR)$', x.strip())]
            if keus:   # tin met een keuze (bv. Mega Charizard X of Y): alleen de promo van deze versie
                namen = [x for x in namen if kaal(keus) in kaal(x)] or namen[:1]
            pro, seen = [], set()
            for x in namen:
                x = re.sub(r'^(?:the|a|an)\s+', '', x, flags=re.I)
                k = zoek_promo(x, p['productId'])
                if k and k not in seen:
                    seen.add(k)
                    pro.append(k)
            products.append({'id': p['productId'], 'name': nm, 'kind': soort, 'price': round(v, 2), 'n': n, 'sets': bron, 'promo': pro[:3], 'date': d})
    products.sort(key=lambda x: x['date'], reverse=True)
    # controle: laadt de foto echt? (soms zegt TCGplayer dat er een foto is, maar geeft het CDN een fout)
    def foto_ok(pid):
        for _ in range(2):
            try:
                req = urllib.request.Request(f'https://tcgplayer-cdn.tcgplayer.com/product/{pid}_200w.jpg', method='HEAD')
                return urllib.request.urlopen(req, timeout=20).status == 200
            except urllib.error.HTTPError:
                return False
            except Exception:
                pass
        return True   # netwerkfout: niet straffen
    te_testen = {c[0] for c in cards if len(c) == 8} | {p[0] for p in gebruikt.values()} | {p['id'] for p in products}
    with concurrent.futures.ThreadPoolExecutor(32) as ex:
        kapot = {pid for pid, ok in zip(te_testen, ex.map(foto_ok, te_testen)) if not ok}
    for c in cards:
        if c[0] in kapot:
            alt = fotos.get(c[7], {}).get(c[6])
            c.append(alt if alt and alt != c[0] and alt not in kapot else 0)
    # kaarten zonder enige TCGplayer-foto: plaatje uit TCGdex (open kaartdatabase)
    zonder = [c for c in cards if len(c) > 8 and not c[8]]
    if zonder:
        try:
            tsets = {kaal(re.sub(r'\s*Base Set$', '', x['name'])): x['id'] for x in tcgdex('/sets')}
        except Exception:
            tsets = {}
        naam = {x['id']: x['name'] for x in sets}
        for c in zonder:
            tid = tsets.get(kaal(re.sub(r'\s*Base Set$', '', naam.get(c[7], ''))))
            for nr in ([c[6], c[6].lstrip('0')] if tid else []):
                try:
                    img = tcgdex(f'/cards/{tid}-{nr}').get('image')
                except Exception:
                    img = None
                if img:
                    c[8] = img + '/low.webp'
                    break
        print('zonder foto na TCGdex:', sum(1 for c in zonder if not c[8]), 'van', len(zonder))
    products = [p for p in products if p['id'] not in kapot]
    for p in products:
        p['promo'] = [x for x in p['promo'] if x not in kapot]
    for x in list(gebruikt):
        if x in kapot:
            del gebruikt[x]
    print('foto ontbreekt op het CDN:', len(kapot))
    data = {'t': today, 'src': 'tcgcsv.com (TCGplayer-marktprijzen, USD)', 'sets': sets, 'cards': cards,
            'promos': [list(v) for v in gebruikt.values()], 'products': products}
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
    print(f"{len(sets)} sets, {len(cards)} kaarten, {len(products)} tins/ETB's "
          f"({sum(1 for p in products if p['promo'])} met promo), {len(gebruikt)} promo-kaarten -> {out}")


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'pokemonen.json')
