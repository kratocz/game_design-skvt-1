# Domácí úkol č. 4 – quest design

- **Zadání:** slajdy zadání a ukázková práce od kurzu, zadaný v úterý 2026-11-24; spolu s textem stránky úkolu v Labaverse uložené lokálně v `docs.local/hw04-quest-design/` mimo git (seznam v tamním `ZDROJE.md`). Doslovné znění sem nedáváme, repo je veřejné.
- **Deadline:** úterý 2026-12-15 23:59 (stránka úkolu v Labaverse).
- **Odevzdáno:** v Labaverse v úterý 2026-12-15 ve 23:55 (čas uvedl autor), čeká na hodnocení. Odevzdané PDF je verze s ilustrací na straně 2 z commitu `1a2e5f3`.
- **Interní cíl (aktualizace 2026-12-13):** finální dokument, graf a dialog pokud možno dokončit v pondělí 2026-12-14 přes den. Autor bude dostupný jen omezeně, nejpozději přibližně do 17:30, s možností dalších časových výpadků; neplánovat jeho večerní účast. Úterý 2026-12-15 je rezerva pro nedokončenou práci, kontrolu a odevzdání před závazným termínem 23:59. Předchozí cíle 2026-12-11 a 2026-12-13 nebyly splněny.
- **Hodnocení:** maximálně 20 bodů.
- **Stav (2026-12-13):** hlavní tvůrčí brainstorming dokončen, žánr detektivní vyšetřování a prostředí space cowboy sci-fi – vesmírná loď vybrány. Aktuální rozhodnutí a předání pro Claude Code jsou v [navrh.md, kapitoly 12–13](navrh.md#13-dokončení-brainstormingu--detektivní-mechanika-spravedlnost-a-identita-2026-12-13). **2026-12-14:** první úplná verze dokumentu je v [`odevzdani/`](odevzdani/), viz [Zpracování](#zpracování-2026-12-14-claude-code); odevzdáno 2026-12-15 ve 23:55, čeká na hodnocení.
- **Branch:** `student-krato-homeworks`

## Co zadání chce

Navrhnout kratší quest pro jednu kombinaci žánru a prostředí z nabídky kurzu a sepsat ho do jednoho dokumentu se třemi povinnými částmi.

**Žánry (vybrat jeden):** detektivní vyšetřování, intriky, rodinné drama. Zadání to rámuje jako cvičení vystoupit z komfortní zóny a psát to, co hra potřebuje.

**Prostředí (vybrat jedno):** prostředí je dvojice settingu (typ hry) a konkrétního místa, protože malé questy mají pokrýt celou mapu a musí sedět na určité místo ve hře.

- středověk – vesnice
- high fantasy – dvůr místního markraběte
- pirátský Karibik – taverna
- noir – Chinatown
- dieselpunk – přístaviště vzducholodí
- space cowboy sci-fi – vesmírná loď

**Povinné části dokumentu:**

1. **Anotace a popis postav** – premisa questu a postavy, které v něm vystupují, nejvýš jedna strana.
2. **Flow graph** – grafické znázornění průběhu questu a jeho větvení; nástroj Twine nebo jakýkoli jiný.
3. **Příklad dialogu** – lineární dialog mezi postavami questu, nejvýš jedna strana. Má vykreslit atmosféru prostředí a vztahy mezi postavami; může obsahovat i gesta.

**Volitelná část – reálie světa:** když je pro pochopení premisy potřeba svět dokreslit, patří to do samostatné části, taky nejvýš jedna strana.

**Odevzdání:** dokument jako příloha v Labaverse, nebo odkaz na něj v komentáři; u odkazu musí být nastavené, že ho kdokoli s odkazem může komentovat.

## Upřesnění z lekce 2026-11-24 a z Discordu kurzu

Z přepisu konce lekce o worldbuildingu (nahrávka autora v Plaudu, zhruba 92.–97. minuta, přečteno 2026-11-29) a z kanálu úkolu na Discordu (přečteno 2026-11-29).

- **Papírový design:** nic se neimplementuje, jde o návrh questu na papíře.
- **Větvení s jasným koncem:** flow graph má ukázat rozhodování (na co se hráč zeptá, co mu postava odpoví) a v ideálním případě vést k jednomu jasnému konci, nebo ke dvěma až třem; počet konců je na studentovi.
- **Twine** lektorka doporučuje jako nejlepší nástroj na flow graph; v praxi ho běžně používají a studenti dřívějších běhů s ním neměli potíže.
- **Žánr a prostředí jsou zadané schválně:** student si má zkusit situaci, kdy šéf přijde s žánrem, který si sám nevybral. Prostředí má dát questu atmosféru a prostor pro worldbuilding (téma lekce 2026-11-24).
- **Místo je primární lokace questu:** na dotaz v kanálu úkolu lektorka potvrdila, že zvolené místo je hlavní místo, kde se quest odehrává; quest tedy může zavést i jinam, těžiště ale má mít tam.
- **Hodnotí druhá lektorka kurzu,** která zná i kritéria hodnocení; podrobné dotazy patří na ni, obecné do kanálu úkolu na Discordu.
- **Termín** platí do konce kurzu, 15. 12.; poslední lekce je podle lektorky zhruba v polovině prosince.

## Ukázková práce

Ukázka od kurzu (lokálně `docs.local/hw04-quest-design/DU4-priklad.pdf`) má tři strany a jiné téma i prostředí, než nabízí zadání. Pro představu o rozsahu a tónu:

- **Historická poznámka** (celá strana) vysvětluje pravidla světa, která hráč potřebuje znát před rozhodnutím: co společnost čeká, co zakazuje zákon a jakou cenu má každá volba. Z toho plyne, že cílem questu není samotná konfrontace, ale jak se k ní hráč postaví a jak z ní vyjde.
- **Anotace** je krátký odstavec se spouštěčem questu a pak tři postavy po jednom odstavci (vzhled, povaha, motivace, vztah k ostatním a co jejich linie hráči odemkne). Na konci je designová poznámka, že quest může začít na více místech hry a po spuštění se ostatní spouštěče vypnou.
- **Dialog** má asi deset replik, gesta jsou v hvězdičkách a končí hákem do další části questu.
- **Flow graph** ukázka neobsahuje, takže pro něj vzor od kurzu nemáme.

## Zásada: originalita

Rozhodl autor 2026-11-29: při celé tvorbě questu se průběžně hlídá originalita, ne až před odevzdáním. Inspirace jsou v pořádku a jsou sepsané v [`otazky.md`](otazky.md) (bod 3), kopie ne.

- **Vlastní jména a pojmy:** postavy, rasy, lodě, organizace, technologie i názvy míst jsou vlastní. Nic z inspirací (Star Trek, Stargate Universe, Asimov, „Já, robot“) se nepřebírá ani v lehce pozměněné podobě, například pozitronický mozek nebo Asimovovy tři zákony robotiky doslova; vlastní varianta pravidel pro androidy ano.
- **Vlastní zápletka:** když se premisa nebo obrat podobá konkrétnímu filmu, epizodě či povídce, zapíše se to a zápletka dostane vlastní odbočku. Typický případ: android podezřelý z vraždy je jádro filmu „Já, robot“.
- **Postavy nejsou kopie:** postava inspirovaná někým (třeba intrikující vědec po vzoru Rushe) musí mít vlastní motivaci, minulost a vztahy, ne jen jiné jméno.
- **Nápady jsou autorovy:** hlavní nápady a směrování příběhu má mít autor (potvrdil 2026-11-29). Agent se ptá, nabízí stavební kameny a rozbor možností (co z volby plyne pro větvení, rozsah, konce), upozorňuje na podobnosti s inspiracemi a na díry v logice, ale premisu, zápletku, postavy a konce za autora nevymýšlí; texty píše podle autorova směru a autor je upravuje. Kurz AI povoluje jako pomocníka, nápady ale mají být vlastní a do úkolu se uvádí, do jaké míry byla AI použitá (viz `AGENTS.md`).
- **Kontrola:** u každé hotové části (anotace, reálie, flow graph, dialog) se projde seznam inspirací a hledá se převzaté jméno, pojem nebo zápletka; před odevzdáním proběhne kontrola celého dokumentu.

## Nástroje

Nainstalované 2026-11-29 a ověřené na testovacím questu (Twee → hratelné HTML → zpět do Twee beze ztráty pasáží, odkazů a pozic; graf z Graphvizu včetně diakritiky; autor soubor Twee naimportoval do Twine a mapa ukázala pasáže, šipky i pozice ze souboru).

- **Twine 2.12.1:** `brew install --cask twine-app`, aplikace v `/Applications/Twine.app`.
- **Tweego 2.1.1** (nativně pro arm64): oficiální binárka pro macOS je jen pro Intel a `go install` na tagu `v2.1.1` selže na nesouladu cesty modulu s verzí. Proto klon `~/IdeaProjects/github.com/tmedwards/tweego` (`upstream` je původní repo, `origin` fork `kratocz/tweego`), v něm `go mod tidy` (repo nemá `go.sum`) a `go -C <klon> build -o <cíl>/tweego .`; binárka je v `~/.local/bin/tweego`. Od tagu se `main` liší jen soubory v `.github/`.
- **Formáty příběhů pro Tweego** jsou vytažené z `app.asar` Twine 2.12.1 do `~/.storyformats` (Harlowe 3.3.9, SugarCube 2.37.3, Chapbook 2.3.1 a další) skriptem `python3 -I tools/twine_formats.py`, takže Tweego i Twine používají stejné verze. Tweego tam hledá samo; `tweego --list-formats` je vypíše. Po aktualizaci Twine se skript spustí znovu.
- **Graphviz** (`dot`) byl nainstalovaný už dřív.

## Rozhodnutí

- **Nástroj na flow graph (2026-11-29):** quest se píše jako textový soubor ve formátu Twee (Twine 2 ho umí importovat i exportovat) a leží v repu. Obrázek flow graphu do odevzdaného PDF se generuje z téhož souboru přes Graphviz, aby graf a quest vždycky odpovídaly. Twine (cask `twine-app`) slouží k prohlížení mapy a proklikání questu; hratelné HTML z Twine nebo Tweego jde přidat jako bonus. Celý postup je ověřený na testovacím questu (viz Nástroje).

## Další kroky

Stav k 2026-12-13, ponecháno jako záznam. Všechny kroky i předání níže jsou splněné: zpracování proběhlo 2026-12-14 až 15 a úkol je odevzdaný (viz [Zpracování](#zpracování-2026-12-14-claude-code)).

- [x] Přečíst kanál úkolu na Discordu kurzu a přepis lekce z út 2026-11-24 (Plaud), jestli lektorka něco upřesnila (2026-11-29).
- [x] Projít otázky k rozhodnutí v [`otazky.md`](otazky.md), počínaje žánrem a prostředím (rozhodnuto 2026-12-13 až 15).
- [x] Potvrdit interní cíl a zapsat ho do tabulky Termíny v `AGENTS.md` (2026-11-29).
- [x] Vybrat nástroj na flow graph: Twee + Graphviz, Twine na prohlížení (2026-11-29).
- [x] Projít látku lekce o worldbuildingu z 2026-11-24 (nahrávka v Plaudu), kdyby quest potřeboval samostatnou stránku reálií světa (2026-12-13, `navrh.md` 12.6; PDF má reálie na straně 2).

### Aktuální předání (2026-12-13)

Novější rozhodnutí v kapitolách 12–13 `navrh.md` mají přednost před staršími pracovními variantami. Autor potvrdil, že rozsah již stačí a další rozšiřování námětu před termínem není žádoucí. Pro Claude Code: začít oddílem 13.6, dokončit anotaci, reálie dle potřeby, Twee/Graphviz, lineární dialog a PDF podle AGENTS.md. Zachovat autorova rozhodnutí, kontrolovat originalitu, čitelnost a všechny dosažitelné konce i návraty po chybných volbách. Finální verzi nechat autorem zkontrolovat před odevzdáním; nezávislou oponenturu může provést ChatGPT textově. Starší plánované kroky výše ponechány jako historie.

### Podíl autora a AI (2026-12-13)

Průběžná evidence spolupráce pro přiznání použití AI v odevzdávaném dokumentu; zatím nejde o závěrečné vyúčtování práce. Je to stav k 2026-12-13: skutečný podíl popisuje zápatí „Použití AI“ na straně 4 PDF a sekce Zpracování níže.

- **Petr Kratochvíl – autor a game designer:** vlastní námět, filozofické téma práv androidů, koncepce světa, hlavní zápletka a motivace pachatele, zásadní rozhodnutí o hratelnosti a rozsahu, kapitánův postoj, nápad s energetickou anomálií a detailní diagnostikou, větve týkající se práv, odpovědnosti a obnovy osobnosti ze zálohy i závěrečná otázka identity. Autor aktivně rozvíjel, opravoval a vybíral návrhy v hlasové diskusi; například odmítl nevěrohodné chybějící časové značky a rozhodl o opravitelných dialogových volbách a nejistotě až do přiznání.
- **ChatGPT (hlasový brainstorming):** vedení diskuse otázkami a oponenturou, nabídka variant a konkrétních dílčích nápadů (např. vzájemná alibi, kombinace diagnostiky a svědectví, interpretace časově známého příchodu, morální konfrontace a návrhy replik), rozbor logiky, herního větvení a přiměřeného rozsahu, dohledání žánrového argumentu v podkladech a strukturovaný zápis autorských rozhodnutí do repozitáře. Nešlo jen o přepis; některé dílčí návrhy AI autor přijal nebo společně rozpracoval.
- **Claude Code:** dosavadní pomoc s evidencí zadání, nástroji a kritickým rozborem návrhu; navazující redakce, Twee, graf a sestavení dokumentu jsou plánované, nikoli již provedené. Případnou další textovou oponenturu ChatGPT uvést až po jejím skutečném provedení.

Orientačně lze pro dosavadní **tvůrčí návrh** vyjádřit převahu autorského přínosu jako zhruba tři čtvrtiny autor a jedna čtvrtina AI (subjektivní odhad ChatGPT pro diskusi s autorem, nikoli měření času, počtu nápadů nebo podílu na celém úkolu; autor jej zatím výslovně nepotvrdil). Pro odevzdání je přesnější slovní popis než procenta. Podíl na samotném psaní a technickém zpracování bude pravděpodobně výrazně odlišný; neodhadovat ho před dokončením. Ve finálním přiznání uvést také skutečně provedené práce Claude Code a autorovu kontrolu, pokud proběhne, bez tvrzení, že AI pouze přepisovala, či že sama vymyslela celý quest.

Pracovní formulace k pozdějšímu schválení autorem: „Námět, hlavní příběhové a filozofické myšlenky a rozhodnutí o designu jsou moje. ChatGPT jsem využil jako partnera pro brainstorming, návrhy dílčích variant, kritickou kontrolu logiky a strukturování poznámek. Při redakčním a technickém zpracování jsem využil AI v rozsahu uvedeném ve finální verzi.“ Poslední větu před odevzdáním nahradit konkrétním popisem skutečně vykonané práce.

### Zpracování (2026-12-14, Claude Code)

Podle předání výše a `navrh.md` 13.6. Autor 2026-12-14 schválil hlavní návrhy zpracovatele (viz níže); PDF pak průběžně četl a 2026-12-15 ve 23:55 úkol odevzdal.

**Co vzniklo:**

- [`quest.twee`](quest.twee): zdroj questu ve formátu Twee (SugarCube), 16 pasáží včetně pozic na mapě Twine. Z něj se kreslí graf i sestavuje hratelná verze, takže si odpovídají.
- [`odevzdani/Kratochvil-DU4-quest-design.pdf`](odevzdani/Kratochvil-DU4-quest-design.pdf) (zdroj `.html` vedle něj): čtyři strany, na každé jedna část: anotace a postavy, reálie světa, flow graph, ukázka dialogu s přiznáním použití AI.
- `tools/twee_dot.py` (Twee → Graphviz a kontrola questu) a `tools/build_hw04.sh` (graf, PDF a hratelná verze jedním příkazem z kořene repa: `bash tools/build_hw04.sh`).
- `tools/hw04_walkthrough.js`: průchod hratelnou verzí v prohlížeči (kliká na skutečné odkazy a po každém kroku kontroluje pasáž, stav proměnných a text; nakonec vykreslí každou pasáž ve všech 32 kombinacích stavu). Spuštění přes Playwright MCP: v kořeni repa pustit `python3 -m http.server 8123 --bind 127.0.0.1`, otevřít `http://127.0.0.1:8123/docs/homeworks/04-quest-design/odevzdani/Kratochvil-DU4-quest-design-hratelna-verze.html` a nástroji `browser_evaluate` předat `async () => { const src = await (await fetch('/tools/hw04_walkthrough.js')).text(); return (0, eval)('(' + src + ')')(); }`. Takto ze souboru prošel 2026-12-16 nad odevzdanou verzí: 16 pasáží, 29 kontrol, 512 vykreslení bez nálezu. Hra si pamatuje rozehraný stav v prohlížeči, proto se před opakováním smaže `sessionStorage` a stránka se načte znovu. Texty v kontrolách odpovídají finální verzi questu; po změně textu pasáže je potřeba upravit i je.
- [`otazky.md`](otazky.md) s rozhodnutími a [`odlozene-napady.md`](odlozene-napady.md) s tím, co se do questu nedostalo.

**Ověřeno:**

- Limity stran na vykresleném PDF: každá ze čtyř částí zabírá právě jednu stranu.
- `python3 -I tools/twee_dot.py --check quest.twee` prochází quest i se stavem proměnných: konfrontace a přiznání jsou dosažitelné jen se všemi třemi zdroji, rozhodnutí u kapitána jen po přiznání a z každého stavu vede cesta k některému konci. Náprava má jediný vstup, z konce „nástroj“.
- Hratelná verze v prohlížeči: první verze prošla 2026-12-14 (předčasná návštěva kapitána i pachatele, odmítavá volba, konec přes nápravu). Finální verzi po oponentuře ChatGPT prošel 2026-12-15 skript v prohlížeči (29 kontrol, včetně nových vět v koncích A a B): všech 16 pasáží, kapitán v šesti stavech, Corin před třemi zdroji ve třech stavech, oba slabé argumenty a přímý návrat do konfrontace, návrat po uznané lži, přiznání a všechny tři konce; každá pasáž vykreslená ve všech 32 kombinacích proměnných bez chyby makra a bez zbytků značek.
- Nezávislá oponentura (další instance AI, 2026-12-14) proti zadání a kapitolám 12–13. Zapracováno: tři zdroje dřív neurčovaly pachatele jednoznačně (viz návrh „záznam odpojení“ níže); hráč jen obcházel návštěvy, proto v konfrontaci přibyla volba argumentu; rozpor „z kóje není vidět“ a „svědek viděl pachatele“; chybějící motiv odplaty a Corinův postoj v ukázce dialogu; nejasná věta o platnosti směrnic; širší výčet podílu ChatGPT; legenda grafu a větší písmo. Nezapracováno: podezření na lidské členy posádky quest neřeší a mechanismus smrti zůstává podle 13.1 neurčený.

- Druhá nezávislá oponentura (model Opus, 2026-12-15; četl jen PDF, `quest.twee` a zadání): 25 nálezů. Zapracováno: ukázka dialogu připisovala jména Arlově diagnostice, která je nezná; anotace nerozepisovala, co který ze tří zdrojů dokládá; obě slabé volby v konfrontaci vedly ke stejnému textu s opakovaným hlášením; Corin po uznané lži znovu opakoval hlášení (nová proměnná `$lez`); kapitán za hráče navrhoval Arla i tehdy, když hráč věděl víc (pět stavů místo tří); Corinova výpověď se střídavě jmenovala „záznam“ a „hlášení“; drobné formulace. Vítězný argument teď nejdřív vyvrací hlášení dvěma přístrojovými záznamy (součet a diagnostika) a Beryl jen jmenuje, kdo přišel v 03:05. Nezapracováno, protože jde o autorova rozhodnutí: způsob smrti (13.1), kdo a kde soudí (13.4), kostka jako obraz náhody (11.5), přijatá replika „Nelituji toho…“. Hvězdičky kolem gest odpovídají ukázkové práci kurzu.

- Třetí nezávislé čtení (stejný model jako zpracovatel, 2026-12-15; jen PDF, `quest.twee` a zadání): 20 nálezů. Zapracováno: PDF neříkalo, že se Arlo sám připojil v 01:50 a že druhé připojení je právě 03:05, takže se dedukce nedala dopočítat; hráč bez Beryla nevěděl, co mu chybí (nápověda podle stavu); po slabém argumentu vede odkaz rovnou zpět do konfrontace; o uznané lži ví rozcestník i kapitán; Berylova pochybnost zní „přišel poprvé, nebo se do kóje jen vracel“; „ve zkratu“ se u androida četlo jako porucha, proto „v afektu“; přiznání v questu obsahuje přijatou repliku o lítosti; popisky hran v grafu mají bílý podklad, návraty se kreslí obousměrně a legenda je srovnaná. Nezapracováno, protože jde o autorova rozhodnutí: způsob smrti (postrádala ho všechna tři čtení; autor ho pak doplnil, viz níže), který soud androida soudí, tón žánru, věty „Zastával ses jich“ (návrh 12, kapitánova připomínka) a „Chtěl jsi ho chránit“ (13.4).

- Závěrečná oponentura ChatGPT (2026-12-15, [`oponentura-chatgpt.md`](oponentura-chatgpt.md)): překážku odevzdání nenašla. Autor schválil všech pět úprav, které z ní zpracovatel doporučil: čárkované hrany v grafu jsou zase jednosměrné, protože obousměrné vypadaly jako cesta do konfrontace bez tří zdrojů (2.1); konce A a B v hratelné verzi říkají dvěma větami, co volba znamená pro ostatní androidy, podle kapitoly 5 návrhu (2.2); konec A má místo „Chtěl jsi ho chránit“ neutrální „Ušetřil jsi ho vypnutí, a právě tím jsi ho vystavil možnosti odsouzení“ (2.3); reálie na straně 2 říkají, že výsledek soudu a uznání směrnice mimo loď quest záměrně nechává otevřené (2.4); zápatí o použití AI jmenuje závěrečnou oponenturu ChatGPT.
- **Vysvětlení názvu, způsob smrti a Corinova lítost** (rozhodnuto autorem 2026-12-15): „hody kostkou“ vysvětlují reálie, Corinova karta, dialog, pasáž Přiznání i poznámka v grafu (tentýž android se ve stejné situaci nemusí rozhodnout stejně; odpovědnosti ho to nezbavuje) a slova „jeden ze sta“ zazní v dialogu doslova; věta „Náhoda mě neomlouvá, ten hod byl můj“ je návrh zpracovatele podle 11.5 (první polovinu autor doplnil 2026-12-15 večer, aby bylo jasné, k čemu se „hod“ vztahuje); karta říká „Lituje způsobu, ne pohnutky“.

**Rozhodnuto autorem 2026-12-14:**

- Název questu „Jeden ze sta“ (z variant navržených Claude Code; první návrh „Škoda na majetku“ autor odmítl jako úřední).
- Úvod říká výslovně „průzkumná vesmírná loď“ a „poslední lidská kolonie“ („průzkumná loď“ a „osada“ zněly pozemsky).
- **Záznam odpojení:** diagnostika novějšího modelu zaznamená i odpojení (krátký překmit) a žádné tam není. Uzavírá díru z oponentury: bez něj by stejně dobře mohl chybět druhý svědek, který by odešel a vrátil se.
- **Volba argumentu v konfrontaci:** hráč vybírá, čím pachatelův záznam vyvrátí; jen svědek nebo jen součet nestačí a pachatel je odrazí, všechny tři zdroje dohromady ne. Vychází z 12.4 („vhodná kombinace indicií a otázek“) a 13.2 („ne jen mechanické odškrtnutí návštěv“).
- **Jméno Beryl** místo původního návrhu „Bren“, který český čtenář zná jako zbraň. Jména kapitána (Viktor Halas), androidů Arlo, Corin a Dov a příjmení technika (Brázda) zůstávají.
- **Časy a vzdálenost:** smrt mezi 02:00 a 03:00; kamerové záznamy chybí mezi 01:30 a 03:30; připojení k okruhu v 01:50 (Arlo) a 01:54 (Beryl), druhý pokles v 03:05; pachatelovo hlášení tvrdí dobíjení od 01:45 do páté hodiny bez přerušení; nejbližší soud a základna jsou dva měsíce letu daleko; náprava přichází „o několik týdnů později“.
- **Místa a postoje:** Arlo ve strojovně a otevřeně pro práva, Beryl v nákladovém prostoru a spokojený s rolí nástroje, Corin v servisní šachtě a mezi těmi, kdo žádají práva.
- **Nápověda a kamery:** kamery hráč zjišťuje u lodního počítače a nápovědu dává kapitán, když hráč přijde s nepodloženým obviněním (v 11.7 obojí dělal živý technik).
- **Ukázka dialogu:** konfrontace v servisní šachtě včetně přiznání.
- **Přiznání použití AI:** znění na poslední straně zůstává; autor PDF prošel a odevzdá ho, až s ním bude spokojený.
- **Jméno lodi a technika:** loď zůstává Hraničář; technik se jmenuje Igor Brázda (původní návrh „Ota“; autor vybral 2026-12-15 z alternativ zpracovatele).
- **Způsob smrti (rozhodnuto 2026-12-15, mění 13.1):** elektrický výboj. Corin v přiznání říká: „Vešel jsem dovnitř, položil mu dlaň na hrudník a pustil do něj proud z vlastních článků. Jeden výboj. Srdce se zastavilo dřív, než se stačil probudit.“ Větu navrhl zpracovatel, autor ji vybral ze tří možností (výboj, udušení, přívod vzduchu); stojí v ukázce dialogu i v pasáži Přiznání. Plyne z ní, že Brázda spal a že se android z údržby do kajuty dostane.

- **Ilustrace na straně 2 (rozhodnuto autorem 2026-12-15 večer):** kresba scény v servisní šachtě, vygenerovaná v ChatGPT podle zadání, které navrhl zpracovatel a autor upravoval (třetí pokus). Zpracovatel upozornil, že helma androida vzdáleně připomíná známý filmový oblek; autor ilustraci přesto chtěl, i kvůli reakci lektorky. Že ji vygeneroval ChatGPT, uvádí zápatí o AI na straně 4; popisek pod obrázkem jen jmenuje scénu. Do PDF jde zmenšená `obrazky/realie-corin.jpg`; původní PNG a nepoužitá kresba lodi zůstaly mimo git.

**Otevřené (vědomě ponechané):**

- Tón „space cowboy“ je podle dvou oponentů v dialogu znát jen z motivu hranice; autor ho neměnil.
- Věta „Zastával ses jich“ v hratelné verzi předpokládá postoj, který hráč nevyslovil; vychází z autorova návrhu (12), zůstává.
- Bez výslovné reakce autora zůstávají drobnosti: kóje stojí v řadě za sebou a z jedné není vidět do druhé, loď ukládá jen hodinové součty odběru okruhu, kapitán vydává místní lodní směrnice, postih technika je „kázeňský postih a srážky z platu“ (z možností v kapitole 3).

**Odevzdáno:** v Labaverse v úterý 2026-12-15 ve 23:55, čtyři minuty před termínem (čas uvedl autor); čeká na hodnocení. Přílohy podle autora: PDF a ZIP s hratelnou verzí. PDF odpovídá commitu `1a2e5f3` (306 306 bajtů, čtyři strany, ilustrace na straně 2), text je v [`odevzdani/text-odevzdani.md`](odevzdani/text-odevzdani.md). Totéž PDF a hratelná verze jsou ve složce na Google Drive (odkaz v textu odevzdání, sdílení „kdokoli s odkazem může komentovat“ podle autora); velikosti obou souborů na Drive ověřil zpracovatel proti místním ve 23:57 (306 306 a 626 978 bajtů, nahrané ve 23:54). Kanál úkolu na Discordu přečten naposledy 2026-12-15 ve 22:23, nic nového od lektorek.
