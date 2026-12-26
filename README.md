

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

**Update-balk (versie 21).** De app kijkt elke paar minuten (en als je hem weer opent) of er online een nieuwere versie staat. Is dat zo, dan verschijnt bovenaan een balk met "Vernieuwen"; je voortgang blijft bewaard.

**Alles selecteren (versie 22).** In de kluis selecteert "Alles selecteren" in één tik alle kaarten van het huidige spel (behalve verzamelkaarten), om ze te verkopen of om te zetten in diamanten. Nog een keer tikken ("Niets") maakt de selectie leeg.

**Kluis per kaartset en vitrine beschermd (versie 23).** In de kluis kies je met een keuzelijst één kaartset (met aantal kaarten) of alle sets; "Alles selecteren", "Onder €1" en "Dubbelen" werken dan alleen binnen die set. Kaarten die in je vitrine staan krijgen een label "Vitrine" en worden nooit verkocht, omgezet of gebruikt voor een upgrade; haal ze eerst uit de vitrine als je dat wel wilt.

**Alle Pokémon-boosters, tins en ETB's (versie 24).** `pokepacks/pokemonen.py` haalt via TCGCSV alle Engelse Pokémon-sets met een los boosterpack op (96 extra sets, van 2002 tot nu), plus tins, mini tins en Elite Trainer Boxes met hun promo-kaart. In de app kies je bij de boosters een tijdperk; onder "Tins & ETB's" koop je een product: de promo-kaart gaat meteen je kluis in en de boosters komen bij "Ongeopend". Elke kaart heeft een foto: ontbreekt die bij TCGplayer, dan leent de kaart de foto van dezelfde kaart of komt hij uit TCGdex.

**Premium collections, ex boxes en Japanse packgroottes (versie 25).** Onder "Tins & boxen" staan nu ook premium collections en ex/V boxes, met promo-kaarten waar TCGCSV ze kent (oude EX-kaarten worden niet meer verward met nieuwe ex-kaarten). Japanse packs hebben nu het echte aantal kaarten: 5 bij gewone sets, 7 bij Pokémon Card 151, 6 bij 30th Celebration en 10 bij high class packs.

**Ranglijst (versie 26).** In Profiel kies je een naam en kom je op de ranglijst met je vrienden, met drie tabbladen: level, duurste kaart en aantal geopende packs. De scores staan in een gratis Supabase-project ("packkist"). Alleen naam, level, packs en duurste kaart gaan online. Elke speler krijgt op zijn toestel een geheime sleutel, zodat niemand anders zijn score kan aanpassen; namen zijn uniek.

**Ranglijst in de menubalk (versie 27).** De ranglijst heeft nu een eigen knop "Ranglijst" onderaan, met een uitroepteken zolang je nog niet meedoet, en op de startpagina staat een uitnodiging "Nieuw: de ranglijst". Ook wie nog geen naam heeft, ziet wie er bovenaan staat.

**Voortgang overzetten (versie 28).** Een app op je beginscherm heeft zijn eigen geheugen. In Profiel maak je een overzetcode van 6 tekens (24 uur geldig, via Supabase) of kopieer je je voortgang als tekst; in de andere app vul je die in. Een lege app toont op de startpagina "Al eerder gespeeld?".

**Gratis packs na elkaar (versie 29).** Heb je meerdere gratis packs (van je level of het rad), dan opent één tik ze allemaal: na elk pack telt een balk af ("Volgende gratis pack over 3…") en gaat het volgende vanzelf open. Met "Stop" pauzeer je; "Houden"/"In mijn verzameling" gaat meteen door.

**Mengelsmoes (versie 30).** Gratis packs (van je level of het rad) zijn nu een mengelsmoes: 5 kaarten, elk uit een ander mystery pack van het spel en zo veel mogelijk uit verschillende sets, alles door elkaar.

**Ruilen en live toppulls (versie 31).** De knop onderaan heet nu "Vrienden", met drie tabbladen: Ranglijst, Ruilen en Toppulls. Bij Ruilen bied je een kaart aan met een code van 6 tekens; een vriend vult de code in en biedt een kaart terug, en als jij accepteert wisselen de kaarten vanzelf van kluis (kaarten in een ruil zijn vergrendeld). Kaarten vanaf €200 en PSA 10-slabs verschijnen in de live balk op de startpagina en bij Toppulls (48 uur). Alles via het Supabase-project, met de geheime sleutel per speler.

**Weekcompetitie en grading-dienst (versie 32).** Bij Vrienden → Ranglijst staat het tabblad "Deze week": de duurste pull van de week (maandag t/m zondag). Op maandag krijgt de winnaar van vorige week een gouden badge, €25 en 2 gratis mengelsmoes-packs. "Laat beoordelen" is nu een grading-dienst: stuur een kaart op (Standaard 24 uur, 25 diamanten, of Express 1 uur, 75 diamanten); de kaart staat dan bij "Bij de grader" in je kluis en is vergrendeld tot het cijfer binnen is.

**Kerstpack en Packkist Wrapped (versie 35).** Van 24 tot 30 december staat het Kerstpack op de startpagina (5 kaarten uit alle sets met extra kans op toppers, sneeuw bij het openen, max. 5 per dag, €15); van 31 december tot 6 januari wordt het het Nieuwjaarspack met vuurwerk. Van 24 december tot 15 januari kun je Packkist Wrapped 2026 bekijken: je jaar in kaartjes (packs, favoriete spel, beste pull, verzameling, geld, geluksdag, bijzondere momenten) om te delen. Na een update toont de app één keer wat er nieuw is, en de update-balk zegt meteen wat de nieuwe versie brengt.

**Meldingen op je telefoon (versie 33).** De app heeft nu een manifest, een eigen icoon en een service worker. In Profiel (en via een banner op de startpagina) zet je meldingen aan; op een iPhone moet Packkist daarvoor op het beginscherm staan. Abonnementen staan in Supabase (`push_subs`); de Edge Function `send-push` stuurt een melding naar iedereen, alleen met het geheime admin-token.

**Seizoenspas, vriendenprofielen en persoonlijke meldingen (versie 35).** Bij Beloning staat de seizoenspas (Seizoen 1, 24 december t/m 31 maart): punten voor packs (+10), dagbonus (+30), missies (+20), ruilen (+25) en graderen (+15); 50 trappen met diamanten, geld, mengelsmoes-packs, badges en op trap 50 een gegarandeerde topkaart. Bij Vrienden tik je op een naam voor diens profiel (vitrine, badges, beste pull, favoriet spel). Wie meldingen aan heeft en een naam op de ranglijst heeft, krijgt een melding bij een ruilvoorstel of -antwoord, als een kaart terug is van de grader, als iemand hem van plek 1 in de weekcompetitie stoot, en zondag om 18:00 een herinnering. Dit loopt via de tabel `notes`, triggers en een pg_cron-taak die elke minuut de Edge Function aanroept.

**Meer lijn in je geld (versie 34).** Elk pack toont "gem. X% terug" (groen ≥80%, oranje ≥50%, rood daaronder). Een pack kost nooit meer dan de duurste kaart die erin kan zitten plus €1000 (vooral oude sets worden zo goedkoper); de marktprijs staat erbij. Kost een aankoop meer dan een derde van je geld, dan vraagt de app eerst om bevestiging. Bij Beloning staat een spaarpot (€1 per uur, maximaal €20) en wie blut is, krijgt één keer per dag €25 uit het noodfonds.

**Veilinghuis, verzegeld beleggen, happy hour en eigen stijl (live op 8 januari 2027).** Zitten al in de code maar zijn verborgen tot 8 januari (`LATE()`). Veiling: Vrienden → Veiling, kaart veilen met startprijs en duur (1/6/24 uur), bieden met vastgehouden geld, afronding en meldingen via `close_auctions` (pg_cron). Beleggen: booster boxes, tins en ETB's verzegeld bewaren in de kluisbox; de waarde volgt de dagelijkse marktprijs, verkopen levert 90% op. Happy hour: elke dag 30 minuten op een willekeurig moment tussen 11:00 en 21:30 (tabel `happy`), met melding; in die tijd telt het beste van twee packs. Eigen stijl: kaarthoesjes, profielrand (zichtbaar voor vrienden) en openanimatie, te koop met diamanten.

**Nieuwe lay-out (versie 36).** De acties bovenaan de startpagina (Kerstpack, Wrapped, pack van de dag, weekevent, enz.) staan nu in één horizontale schuifbalk met stipjes; het grote "Rip je pack"-blok is weg. Boostertegels zijn gelijk uitgelijnd (naam op 2 regels, prijs en %-label op vaste plekken) en de %-kleuren zijn milder (groen vanaf 70%, oranje vanaf 40%). De menubalk heeft 5 knoppen (Upgrade zit nu in de kluis, bij de vitrine en bij elke kaart). Kortere knoppen (Boosters / Boxen / Mystery, Engels / Japans naast de setkeuze), een compacte vitrine, de beloningen in dagelijkse volgorde (streak, spaarpot, missies, dan het kleinere rad), een vaste koopknop onderaan het boostervenster en meldingen onderaan het scherm.

**Gelimiteerde drop (vanaf 15 januari 2027).** Elke maand op de 15e om 20:00 (Belgische tijd) start een drop: een speciaal pack (€40) met maar 50 stuks voor iedereen samen, maximaal 2 per speler, 3 dagen lang of tot uitverkocht. Inhoud: 5 kaarten uit alle sets van het spel met extra kans op toppers, plus een gegarandeerde topkaart. Voorraad en limiet worden op de server bewaakt (`drops`, `drop_buys`, `buy_drop`); `plan_drops` maakt elke maand de volgende drop aan en `announce_drop` stuurt een melding zodra hij live gaat. Op de startpagina staat de drop in de schuifbalk met een teller.

**Performance update (versie 38).** De service worker (`sw.js`) cachet nu de app en de kaartdata: de pagina zelf komt eerst van het netwerk (updates komen meteen binnen) en anders uit de cache (offline), kaartdata en iconen komen meteen uit de cache en worden op de achtergrond ververst. Timers slapen als de app op de achtergrond staat (zuiniger). Bij het openen van een pack komt een topper eerst omgedraaid tevoorschijn: de kaart trilt en gloeit, het scherm wordt donker, er klinkt een stijgende toon en de kaart draait in slow motion om, met een nieuwe klap en trilpatronen. In Profiel kun je het kantel-effect aanzetten: de holo-glans beweegt mee met de bewegingssensor van je telefoon. "Snel draaien" slaat de spanning over.

**Zoeken in je kluis (versie 39).** In de kluis staat een zoekbalk (naam of set) en filters op zeldzaamheid en waarde (vanaf €1/€10/€50/€200 of alleen slabs), naast de set-keuze; een teller toont "X van Y kaarten" met "filters wissen". "Alles selecteren" en "Onder €1" werken op wat je ziet. Tik op een kaart en daarna op de afbeelding om hem groot en scherp te bekijken, met een holo-glans die je vinger (of met het kantel-effect je telefoon) volgt.

**One Piece verwijderd (versie 40).** One Piece zit niet meer in Packkist (de TCGplayer-foto's hebben een SAMPLE-watermerk). Spelers met One Piece-kaarten of ongeopende One Piece-packs krijgen die eenmalig uitbetaald tegen de volledige waarde; gratis One Piece-packs worden gratis Pokémon-packs. Het pack van de dag en het weekevent slaan One Piece over (Riftbound neemt die beurt over). `onepiece.py` en `onepiece.json` zijn weg en de dagelijkse prijsupdate haalt geen One Piece meer op.

**Dragon Ball verwijderd (versie 41).** Ook Dragon Ball Super (eveneens van Bandai, met een watermerk op de foto's) zit niet meer in Packkist. Kaarten en ongeopende packs worden uitbetaald tegen de volledige waarde, gratis packs worden Pokémon-packs; wie nog spullen van beide spellen had, krijgt één samengevoegde uitleg. De beurt van Dragon Ball bij het pack van de dag en het weekevent gaat naar Star Wars. `dragonball.py` en `dragonball.json` zijn weg.

**Saldo bij elk pack (versie 42).** Een geopend venster (booster, tin, ETB, box…) bedekt de bovenbalk; daarom toont de kop van elk venster rechtsboven je saldo en diamanten. Het wordt automatisch toegevoegd aan elke venster-kop (`.wal`) en ververst samen met de bovenbalk. De kop van een venster blijft vast bovenaan staan als je scrolt (bv. naar de booster boxes), zodat je saldo altijd zichtbaar is.

**The One Ring.** Beroemde kaarten staan in `CHASE` (nu: The One Ring in Lord of the Rings). Hun booster krijgt in de winkel een gouden label, en het pack-venster toont een blok "💍 The One Ring zit in dit pack" met de afbeelding en prijs van elke versie die je kunt trekken (de genummerde 1-van-1 telt niet mee).
Een `CHASE`-kaart kan een `one` hebben: de genummerde 1/1 (The One Ring, €1.840.000) die in de draft-booster de rare vervangt met een kans van 1 op 1.000.000 (`window.PK_RING` forceert hem om te testen). Versie 43.

**Funko Pop! en Palworld verwijderd (versie 44).** Om het aanbod overzichtelijk te houden zijn ook Funko Pop! en Palworld weg. Figuren, kaarten en ongeopende packs worden uitbetaald tegen de volledige waarde, gratis packs worden Pokémon-packs, met één samengevoegde uitleg. Hun beurt bij het pack van de dag en het weekevent gaat naar Lorcana en Magic. Er blijven 5 spellen over: Pokémon, Magic, Lorcana, Riftbound en Star Wars.

**Legendarische kaarten en Hall of Fame (versie 49).** `CHASE` bevat nu meerdere beroemde kaarten (per set-id): Base Set Charizard, Gold Star Charizard, kristallen Lugia, Gengar ex (FRLG), Latias & Latios GX en The One Ring. Een `one`-versie (The One Ring 1/1, of de 1st Edition Charizard PSA 10 van €386.000 met kans 1 op 500.000) wordt in `rollPack` geprikt in plaats van de beste kaart, voor elk spel; een `g`-cijfer maakt er een slab van. De Hall of Fame (Vrienden → Toppulls) leest de Supabase-tabel `fame`: `report_pull` bewaart daar de 100 beste pulls ooit (de gewone `pulls` worden na 7 dagen gewist); de app toont de top 10, elke kaart één keer per speler, met een gouden rand voor 1/1's en PSA 10's. De limiet voor een pull is opgetrokken naar €2.000.000.

**Eén exemplaar per 1/1.** Elke `one`-versie bestaat maar één keer voor alle spelers samen. De Supabase-tabel `ones` (key = set-id, owner) en de view `ones_view` (met spelersnaam) houden bij wie hem heeft. `one_sync(p_id, p_secret, p_have)` krijgt de lijst `one`-kaarten die in de kluis zitten: vrije sleutels worden geclaimd, sleutels die de speler niet meer heeft (verkocht, omgezet, geruild, geveild, spel gewist) worden vrijgegeven. De app roept die aan na een pull, na verkopen/omzetten en elke 20 seconden. `rollPack` prikt de 1/1 alleen als `ONES` hem vrij meldt en de speler een account heeft. Wint iemand anders een gelijktijdige pull, dan wordt een vers getrokken 1/1 (`oneNew`) een gewone versie. Het pack-venster toont "In bezit van X" of "Nog niet getrokken".

**Meer 1/1's en bieden.** Nieuwe `one`-versies: Gold Star Charizard PSA 10 (`E-DF`), kristallen Lugia PSA 10 (`E-AQ`), Underground Sea PSA 10 (Revised, `3ed`) en Enchanted Elsa PSA 10 (Lorcana The First Chapter, set `1`). Elke `one` heeft `pk` (pack) en `img` voor het overzicht "Jacht op de 1/1" bovenaan Vrienden → Toppulls (`oneHuntHTML`). Wie een 1/1 van iemand anders wil, doet een bod in euro: `one_bid` (tabel `one_bids`) en een melding aan de eigenaar; het geld staat apart in `S.oneEsc`. De eigenaar ziet een groene balk en kiest Verkopen of Weigeren (`one_answer`): bij verkopen gaat de eigendom in `ones` meteen naar de koper, en `one_sync` geeft die niet vrij zolang de kaart onderweg is. De koper haalt de kaart op via `my_one_bids`; een geweigerd, ingetrokken (`one_cancel`) of vervallen bod (na 3 dagen of als de eigenaar de kaart kwijt is) geeft het geld terug. `trCard` neemt de `one`-vlag nu mee, zodat een geruilde 1/1 een 1/1 blijft.

**Ruilen in de app (versie 47).** Bij "Kaart aanbieden" kies je na de kaart een vriend (of "Iedereen: deel een code" zoals vroeger). `create_trade` heeft een optionele `p_target`: dan krijgt die vriend meteen een pushmelding (via `notes`), alleen hij kan bieden (`answer_trade` geeft anders 'prive'), en `incoming_trades` levert zijn openstaande voorstellen. In de app verschijnt bovenaan een groene balk ("🤝 Ignace wil met je ruilen" of een binnengekomen bod) die naar Vrienden → Ruilen springt; daar staat "Voor jou" met "Kaart terug bieden" en "Nee, bedankt" (`reject_trade`, met melding aan de aanbieder). `my_trades` geeft ook `target_name`.

**Kerstkalender-pack (24-26 december 2026).** Een apart pack in de carrousel (`#xcal`) met alleen de 32 echte kerstkaarten uit de Pokémon Holiday Calendars 2022-2025 (`HCAL`, vaste TCGplayer-prijzen): 3 kaarten voor €7,50, met per kaart een kans van 1 op 40 op de kerst-Pikachu (SWSH153, ±€45). Alleen beschikbaar op 24, 25 en 26 december (`xcalOn`); de kaarten zitten nergens anders in Packkist. Ze krijgen set `HCAL` ("Holiday Calendar"). `window.PK_XMAS` forceert de Pikachu om te testen.

**Nieuw vanaf 1 januari 2027 (`NY27()`).** Drie functies die al in de code staan maar pas op 1 januari zichtbaar worden:
- *Dagelijkse uitdaging*: elke dag opent iedereen gratis één pack uit dezelfde Engelse Pokémon-set (`chalSet()`, gekozen op de datum). De som van de kaarten gaat via `submit_daily` naar de tabel `daily` (één keer per dag, serverdatum Brussel). Carrouselkaart `#chal` met daglijst; om 23:50 meldt `daily_close` (pg_cron `packkist-uitdaging`) wie won. De winnaar krijgt bij het openen van de app de volgende dag 50 diamanten en een badge.
- *Verlanglijst*: ♡ bij een kaart in een album (`S.wish`, tabel `wishes` via `save_wish`). Trekt een vriend die kaart, dan roept de app `wish_hit` aan, wat een melding geeft en een rij in `wish_hits`. In Vrienden → Ruilen staat de verlanglijst met "Vraag om te ruilen": dat maakt een gericht ruilvoorstel met `p_want` (de gevraagde kaart staat dan vooraan bij het terugbieden). De groene balk bovenaan toont nieuwe hits.
- *Uitgavenoverzicht*: in het profiel, per dag uitgegeven (`addSpend`) tegenover getrokken waarde (`hitDia` → `pulled`), bewaard in `S.led` (wordt nu al bijgehouden), met keuze vandaag/7/30 dagen/totaal en een staafgrafiek van 14 dagen.
De nieuwjaarspop-up (`SP_NEWS`) vermeldt ze.


**Grote nieuwjaarsupdate (versie 51, 1 januari 2027 om 12:00).** Alle uitgestelde functies hangen aan één tijdsgrens `GO_LIVE()` (`GO_TS` = 1 januari 2027 12:00 Brussel; met `window.PK_DATE` te testen): `SP100`, `NY27`, `LATE` en `DROP_LIVE` volgen die allemaal. Bij de eerste start daarna toont de app één pop-up "De grote nieuwjaarsupdate" met `SP_NEWS`, `LATE_NEWS`, `DROP_NEWS` en `ONE_NEWS` (`S.jan1Seen`). De eerste drop loopt van 1 januari 12:00 tot 4 januari 12:00; `plan_drops` slaat een maand over waarin al een drop staat, en happy hour-meldingen starten pas na de grens.

**Weekdrop en maanddrop.** De tabel `drops` heeft een kolom `kind`. `plan_drops` (cron `packkist-drops-plannen`, nu dagelijks om 00:05) plant elke vrijdag 20:00 een **weekdrop** (€40, 50 stuks, max 2, 3 dagen; 5 kaarten + 1 topper uit de duurste 2% tot €400) en op de 15e om 19:00 een **maanddrop** (€150, 25 stuks, max 1, 3 dagen; 5 kaarten + 2 toppers uit de duurste 0,7% tot €1500). De eerste weekdrop loopt van 1 januari 12:00 tot 4 januari 12:00. De app toont beide naast elkaar in de carrousel (`#dropB`, `#dropM`, instellingen in `DKIND`); `announce_drop` stuurt een eigen melding per soort.

**Prestaties met een grote kluis.** De kluis tekent 150 kaarten per keer (`vAppend`, met een `IntersectionObserver` op `#vmore`) en selecteren past alleen de klassen en de balk aan (`vSync`, `vBar`) in plaats van alles opnieuw te tekenen. `inPool(B)` houdt een `Set` bij van de sets met kaarten (in plaats van `POOL.some` per booster), `packTile` onthoudt de top 3 per pack (`TOP3`), en na een box of verkoop achter de overlay wordt alleen de bovenbalk bijgewerkt: `closeOv` tekent het scherm daarna één keer. Gemeten met 3000 kaarten en een 4× tragere processor: een kaart aantikken van 1350 naar 21 ms, het packs-scherm van 870 naar 178 ms, de langste hapering bij een box van 1218 naar 117 ms.

**Opslag-fix (versie 52).** Safari geeft een site maar ±5 MB localStorage; met een grote kluis en de kaartcaches van Magic en Lorcana raakte die vol en mislukte `save()` stil, waardoor na een herstart oude voortgang terugkwam. Nu staan de kaartcaches in IndexedDB (`idb`), bewaart `save()` elke keer ook een reservekopie in IndexedDB (`S.savedAt`, uitgesteld 1,5 s en meteen bij verlaten van de app), maakt het bij een mislukte opslag eerst ruimte vrij en waarschuwt het. Bij het opstarten wordt de reservekopie gebruikt als die nieuwer is dan wat localStorage nog kon bewaren. De tabel `gifts` en `claim_gifts` laten de beheerder een speler eenmalig euro's of diamanten geven (bv. een terugbetaling).

**Cloud-backup (versie 54).** De tabel `cloud_saves` (alleen via functies bereikbaar) bewaart per speler de gecomprimeerde voortgang (`gz` van `S`), met de laatste 3 versies plus de laatste van elke dag (7 dagen). `cloud_save`, `cloud_list` en `cloud_get` controleren de spelerssleutel. De app bewaart elke 10 minuten als er iets veranderd is (`CLOUD.at` tegenover `S.savedAt`), en wanneer de app naar de achtergrond gaat. Bij het opstarten vergelijkt `cloudCheck` de nieuwste backup met `BOOT_SAVED` en biedt hij terugzetten aan. In Profiel staan "Nu bewaren", "Versies" (terugzetten) en "Herstelcode" (`PKR-…`, te plakken bij Voortgang overzetten op een nieuw toestel).

**Performance update (versie 55).** De voortgang staat in localStorage onder `pk4` in een compact formaat (`encState`/`decState`: de kluis als rijen, afbeeldingslinks ingekort met `SPRE`, zeldzaamheid en packnaam als nummer), ongeveer 2,5 keer kleiner dan het oude `pk3`, dat bij de eerste opslag verdwijnt. `save()` verzamelt wijzigingen en schrijft hoogstens om de 0,7 s (`flushSave`), en meteen bij verlaten van de app. `bySet(id)` is een index van de kaarten per set (vervangt 13× `POOL.filter` per set), `buildPack` sorteert de kaarten één keer en zoekt de prijsklassen met binair zoeken, bedragen gebruiken één `Intl.NumberFormat`, `ownMap` en `checkAlbum` worden alleen herberekend als de kluis verandert. Nieuw: **Ruim op** in de kluis (`cleanSheet`) verkoopt dubbele kaarten en houdt van elke kaart het duurste exemplaar; slabs, 1/1's, vitrine, ruil, grader en veiling blijven staan.

**Lichte modus en werk op de achtergrond (voor 1 januari).** `S.lite` (Profiel → Instellingen) slaat confetti en de slowmotion-spanning over en zet met `body.lite` alle CSS-animaties meteen op hun eindbeeld. `quickOpen` verdeelt het openen over de teller-animatie: per tik een stukje packs openen, meteen in de kluis zetten (`S.vault = batch.concat(S.vault)`), de voorraad verlagen en bewaren. Afbreken halverwege verliest dus niets, en `boxSummary(..., 'done')` doet het werk per kaart niet opnieuw. `okIds` gebruikt één opzoektabel bij verkopen en omzetten (was per kaart de hele kluis doorzoeken: "Verkoop alles" na 500 packs ging van 0,8 s naar ±0,1 s).

## Wachtlijst (na 1 januari 2027)

1. **Draaiende kaarten bij openen** — *live sinds versie 58 (26 december), standaard aan*: `spinScreen` in `pokepacks/index.html`, `const SPIN_ON = true` (testen met `window.PK_SPIN = 1`). Daarna verschijnt in Profiel de instelling *Packs openen met draaiende kaarten* (`S.openMode = 'spin'`); `openView` kiest dan `spinScreen` in plaats van `stackScreen`. (voorbeeld: schermopname van Maarten, 26 december). De kaarten van het pack liggen omgekeerd in een raster en gloeien eerst wit. Ze draaien razendsnel (3D) terwijl de achterkant door de zeldzaamheidskleuren flitst, en vallen één voor één stil op hun echte kleur (grijs gewoon, groen ongewoon, blauw zeldzaam, paars hit, oranje grote hit, goud topper), met een tikgeluid. Daarna tik je om te draaien, of kies je "Alles omdraaien". Als keuze in Profiel (*Openen: scheuren / draaiende kaarten*); in de lichte modus meteen het eindbeeld.

**Finale bij snel openen (versie 58).** Na snel openen draaien eerst de 12 beste kaarten (in willekeurige volgorde) via `spinScreen(B, best, {title, done})`, daarna volgt de samenvatting. Uitzetten in Profiel zet `S.openMode = 'tear'`.
