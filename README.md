# Mijn IPTV-lijst

Je eigen M3U-lijst. Plak deze link in je IPTV-app (3MU, IPTV Smarters, VLC, ...):

```
https://raw.githubusercontent.com/9b5vrm57nb-rgb/Tv-app/master/playlist.m3u
```

De repository moet daarvoor **openbaar** zijn. Bij een privé-repository werkt de link niet in een app.

## Zo pas je hem aan

- **Lijst van iemand anders toevoegen:** zet een regel in `bronnen.txt`, bijvoorbeeld
  `Kids | https://iptv-org.github.io/iptv/categories/kids.m3u`
- **Losse zender toevoegen:** zet hem in `eigen-zenders.m3u`.
  Ook je eigen betaalde abonnement hoort hier, als je aanbieder je een M3U-adres geeft.

GitHub bouwt `playlist.m3u` automatisch opnieuw na elke wijziging en elke nacht.
Lokaal kan het ook met `python bouw.py`.

Meer gratis lijsten: https://github.com/iptv-org/iptv/blob/master/PLAYLISTS.md

Zet hier alleen streams in die je legaal mag kijken.

## Pokémon packs openen

Speel online: https://9b5vrm57nb-rgb.github.io/Tv-app/pokepacks/ (of open `pokepacks/index.html` in je browser).

**Packkist**: koop echte boosters (151, Prismatic Evolutions, Evolving Skies, Base Set …) tegen richtprijzen, scheur ze met je vinger open
en veeg kaart voor kaart door de stapel. Elke kaart heeft zijn echte Cardmarket-waarde; verkopen levert 85% op.
Koop ook booster bundels, Elite Trainer Boxen en booster boxen (goedkoper per pack) en vul per set je verzamelalbum. Alles is ook met diamanten te kopen (12 diamanten per euro).
Daarnaast: mystery packs, slabs, pack battles, upgrades, fortuinrad, dagelijkse streak, missies, prestaties en diamanten.

**Nieuw: Magic: The Gathering.** Wissel bovenaan tussen Pokémon en Magic. Magic heeft een eigen thema en 17 echte boosters
(Play, Draft, Collector en Vintage, met kaarten en Cardmarket-prijzen via Scryfall), eigen mystery packs en een album per set.
Krediet, diamanten, level en missies zijn gedeeld; kluis en album zijn per spel.

**Nieuw: Disney Lorcana.** Alle 14 Lorcana-sets als booster (12 kaarten, met Epic, Enchanted en Iconic), 14 eigen mystery packs
(o.a. Prinsessen, Schurken, Mickey & vrienden, Promo en Enchanted), Illumineer's Troves, booster boxen en een album per set.
Kaarten, afbeeldingen en marktprijzen komen via Lorcast.

**Nieuw: One Piece Card Game.** Alle OP-, Extra- en Premium-boosters (24 sets, 12 kaarten per pack met leaders, parallels,
SP, treasure rares en manga rares), 13 eigen mystery packs (o.a. Luffy, Keizers, Leaders, Parallel en De One Piece),
halve displays, booster boxen en een album per set. Prijzen zijn TCGplayer-marktprijzen via TCGCSV; omdat die site geen
rechtstreekse browserverzoeken toelaat, ververst `pokepacks/onepiece.py` elke dag `pokepacks/onepiece.json`
(workflow `onepiece.yml`, handmatig te starten via Actions).

**Nieuw: Riftbound.** Alle uitgebrachte Riftbound-sets (Origins, Spiritforged, Unleashed, Vendetta en Radiance) als booster
van 14 kaarten met epics, alternate arts, overnumbered en signature-kaarten, 13 eigen mystery packs (o.a. Champions, Legends,
Furie & Chaos, Showcase en Nexus), displays en een album per set. Prijzen komen dagelijks via TCGCSV (`pokepacks/riftbound.py`).

Verder: je kiest het spel nu via het menu linksboven, elk spel heeft 11 eigen prestaties naast de algemene, en een
geclaimde missie wordt meteen vervangen door een nieuwe.

**Levels en gratis packs.** Je verdient XP half zo snel als eerst. Elk nieuw level geeft een gratis verzamelpack (een
willekeurig mystery pack dat je op dat level kunt openen); de kaarten daaruit zijn alleen om te verzamelen en kun je niet
verkopen, omzetten of upgraden. Op het fortuinrad zit een zwart PACK-vak (1 op 500) met een gratis mystery pack.

**Nieuw: Pokémon Japan.** In het Pokémon-gedeelte schakel je bij de boosters tussen Internationaal en Japans. Er zijn 63
Japanse sets (Sword & Shield, Scarlet & Violet en Mega), met de Japanse packopbouw: 5 kaarten per pack, high class packs
met 10 kaarten, art rares, special art rares en Master Ball-patronen. Er is ook een mystery pack "Japan". Prijzen komen
dagelijks via TCGCSV (`pokepacks/pokemonjp.py`).

**Nieuw: Funko Pop!** Zesde spel in het menu linksboven. Je koopt mystery boxen per thema (Film, Televisie, Games, Anime,
Disney, Marvel, DC, Star Wars, Harry Potter, Game of Thrones, Sport, Muziek en Iconen) met 3 Pops, waarvan één
verrassingsslot met kans op een exclusive, limited edition of chase. Ook losse mystery packs (Vinyl, Bobble-Head, Glow,
Exclusive, Chase, Grail). De figuren komen uit de TCGplayer-catalogus via TCGCSV (`pokepacks/funko.py`). TCGplayer heeft
maar voor een deel van de Pops een marktprijs; de rest krijgt een schatting op basis van zeldzaamheid en uitvoering.

**Nieuw: Palworld.** Zevende spel in het menu linksboven, met de echte boosters Dawn of Palpagos en Legends Awaken.
Een pack heeft 10 kaarten: 5 commons, 3 uncommons, 1 rare en een hit-slot met double rare, super rare, over super rare,
special, super special en heel soms de Soul. Prijzen komen dagelijks via TCGCSV (`pokepacks/palworld.py`); nieuwe
Palworld-boosters verschijnen vanzelf zodra er een prijs voor een los pack is.

**Nieuw: Star Wars.** Achtste spel in het menu linksboven, met een schakelaar tussen **Unlimited** (9 sets sinds 2024,
16 kaarten per pack met leader, base, hyperspace, showcase en hyperspace foil) en **Destiny** (9 sets uit 2016–2019,
5 kaarten per pack). Prijzen komen dagelijks via TCGCSV (`pokepacks/starwars.py`). Star Wars Miniatures staat ook op
TCGCSV, maar heeft geen prijzen en doet daarom niet mee.

**Nieuw: Dragon Ball Super en verzamelwaarde.** Dragon Ball Super Fusion World is het negende spel: 15 boosters
(Awakened Pulse t/m Reach the God, plus Manga Boosters en Story Booster), 12 kaarten per pack met alt-arts, secret rares,
gold leaders en super alternate arts. Prijzen komen dagelijks via TCGCSV (`pokepacks/dragonball.py`).
In de Kluis staat een nieuw tabblad **Waarde**: de app bewaart elke dag de waarde van je kluis (totaal en per spel) en
toont die als grafiek over 7 dagen, 30 dagen of alles, met de verandering in euro en procent en een verdeling per spel.

**Nieuw: pack van de dag.** Bovenaan de Packs-pagina staat elke dag een echte booster uit een ander spel (in negen dagen
komen alle spellen langs) met 30% korting, maximaal 3 packs per dag. Het eerste pack van de dag geeft ook 25 diamanten.
Tik erop en de app wisselt naar dat spel.

**Nieuw: weekevents.** Elke week (maandag tot maandag) staat een ander spel in de spotlight: dubbele XP en 10% korting op
losse boosters in dat spel, plus drie doelen (10, 25 en 50 geopende packs) met euro's, diamanten en bij 50 packs een
gratis mystery pack en een eventbadge in je profiel. Het eventspel staat gemarkeerd in het spelmenu.
Ook opgelost: de dagwaarden van de verzamelwaarde-grafiek kwamen in versie 15 in de packgeschiedenis terecht; ze staan nu
apart en bestaande opslag wordt automatisch gesplitst.

**Nieuw: vitrine.** Bovenaan de kluis staat per spel een vitrinekast met plek voor je 6 mooiste kaarten (of Pops). Kies
ze zelf, vul de kast met je duurste kaarten of zet een kaart erin vanuit de kaartdetails. Met "Toon" zie je de vitrine
schermvullend, met de totale waarde, klaar voor een screenshot.

**Nieuw: god packs en de nachtmarkt.** Heel soms (1 op 2.000) is een echte booster een god pack: elke kaart is een hit.
Dan gaat er eerst een alarm af met sirenes, trillen en confetti, en liggen alle kaarten verdekt klaar.
Tussen 00:00 en 03:00 opent de geheime nachtmarkt: een verkoper biedt een schaduwbooster (-40%, 2 per nacht) en een
verboden booster (de duurste van het spel, -25%, 1 per nacht) aan, en koopt die nacht je kaarten in voor 95% in plaats van
85%. Om 23:00 brandt er al een lantaarn als voorbode.

**Ontbrekende kaartplaatjes (versie 20).** TCGplayer heeft niet voor elke kaart een foto. Japanse Pokémon-varianten (zoals Master Ball-patronen) lenen nu de foto van dezelfde kaart; wat dan nog ontbreekt komt van TCGdex (open kaartdatabase). Star Wars Destiny-kaarten zonder foto halen hun plaatje uit de community-database van The Coruscant Initiative.
