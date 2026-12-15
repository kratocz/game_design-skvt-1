# DÚ č. 4 – závěrečná oponentura ChatGPT

- **Datum:** 2026-12-15
- **Předmět:** Jeden ze sta, čtyřstránkové PDF, jeho HTML/SVG, hratelná HTML verze, text odevzdání a zdroj `quest.twee` (blob `155edf293a14f05da02e21665158fd223947d37e` při oponentuře).
- **Stav:** práce je podle oponenta vhodná k odevzdání už nyní. Níže jsou doporučení pro poslední drobné doladění, nikoli nové závazné autorské požadavky.
- **Priorita:** termín 2026-12-15 23:59; neotevírat znovu brainstorming, nerozšiřovat quest, nepřidávat nové scény ani mechaniky. Zachovat hotovou odevzdatelnou verzi.

## 1. Celkový závěr

Výsledek zachovává klíčové autorské myšlenky z kapitol 12–13 `navrh.md`, včetně nejistoty o vraždě až do přiznání, kombinace tří zdrojů, opravitelných chyb, dilema práv a odpovědnosti, tří výsledných stavů a otevřené otázky identity obnoveného androida. Podle zdokumentovaného zadání v README jsou splněny povinné části i stránkové limity; reálie jsou vhodným volitelným doplněním a hratelné HTML je bonus. Námět se vešel do čtyř stran, graf je čitelný a vizuální styl konzistentní. Žánrové zařazení podporuje Hraničář, izolace na hranici osídleného vesmíru a lokální odpovědnost za spravedlnost. Nejde o předpověď hodnocení lektorky ani úplný průzkum originality.

Název „Jeden ze sta“ funguje jako významový háček odhalený při přiznání. Arlo a Beryl odlišují postoje nevinných androidů od viny. Doplnění záznamu odpojení a výběru argumentu posílilo dedukci i hráčovu aktivitu. Konfrontace v servisní šachtě má díky práci na rozvodu, gestům, hluku a nedostatku náhradních dílů konkrétní atmosféru. Zvlášť dobře fungují repliky „Tu noc padl ten jeden ze sta“, „Ten hod byl můj“ a závěrečná žádost o dotažení spojky; zachovat i přijatou repliku o lítosti a kapitánovu závěrečnou otázku. Odhalení pachatele je přechodem k hlavnímu morálnímu rozhodnutí, ne koncem questu.

## 2. Doporučené drobné úpravy

### 2.1 Podmíněné návraty ve flow graphu

V PDF na straně 3 může obousměrná přerušovaná hrana mezi „Corin trvá na hlášení“ a „Konfrontace“ vyvolávat dojem, že z předčasného výslechu lze rovnou přejít ke konfrontaci i bez všech indicií. Ve zdroji je přímý návrat podmíněn stavem; graf by to mohl vyjádřit explicitněji, např. stručným popiskem „zpět jen se třemi zdroji“ u příslušného směru. Podobně prověřit, zda návrat k uznané lži nepůsobí jako nepodmíněný přístup. Upravit zdrojové anotace/generátor pouze pokud to nezhorší čitelnost nebo konzistenci s Twee; nejde o nalezenou blokující chybu herní logiky.

### 2.2 Dopad volby na ostatní androidy

Nejcennější obsahová drobnost: finální stavy popisují především osud Corina. V původním brainstormingu (navrh.md, kapitola 5) měl být viditelný i praktický dopad volby na vztahy, iniciativu a spolupráci celé posádky. Stačí nejvýše jedna krátká věta v konci A a B; případně zmínka o pomalejší obnově důvěry v C. Ilustrativní návrhy, nikoli schválené repliky:

- A: „Spolupráce dostává nový základ: androidi mohou převzít iniciativu, ale nová práva přinášejí posádce i nové povinnosti.“
- B: „Loď si zachová dosavadní kontrolu, ale androidi se častěji drží jen výslovných příkazů a vzájemná důvěra slábne.“
- C (volitelné): „Důvěra se obnovuje pomaleji, než kdyby nová směrnice platila od začátku.“

Zachovat morální volbu hráče a nepředstavovat výsledek jako univerzální zákon či automaticky zaručený benefit. Nepřidávat scény ani nezvětšovat PDF; pokud se věty nevejdou do příslušných popisů v grafu, stačí hratelná verze a případně stručná anotace/reálie.

### 2.3 Motivace hráče ve větvi A

Věta „Chtěl jsi ho chránit, a právě jsi ho vystavil možnosti odsouzení.“ předpokládá osobní sympatii či motiv ochrany, který hráč nemusel mít. Přiznat práva mohl i čistě z principu spravedlnosti. Doporučená neutrální náhrada: „Přiznáním práv jsi Corinovi zajistil ochranu života, ale také možnost stanout před soudem a být odsouzen.“ Nebo kratší přirozenější varianta dle zpracovatele. Zachovat paradox práv a odpovědnosti. Jde o drobnost, již dřívější oponenti zaznamenali; respektovat případné pozdější výslovné rozhodnutí autora ji ponechat.

### 2.4 Soud a pravomoc kapitána (volitelné)

Místní lodní směrnice a vzdálený soud nejsou totéž. Není zcela jasné, zda a jak soud mimo loď uzná nově přiznaná práva a osobní odpovědnost. Pro krátký quest je tato abstrakce přijatelná a není třeba vyvíjet právní systém ani rozhodnout rozsudek. Pokud by jedna krátká věta bez nového worldbuildingu pomohla, lze upřesnit, že směrnice platí na palubě a konečné právní posouzení náleží příslušnému soudu. Jinak ponechat jako otevřenou otázku pro budoucí příběhy. Nezaměnit příslib spravedlivého procesu za předem jisté odsouzení.

## 3. Technická a formální kontrola

Zdroj `quest.twee` má 16 herních pasáží; stavová logika vyžaduje tři zdroje před plnou konfrontací a přiznání před hlavním rozhodnutím. Všechny tři výsledné stavy mají cestu a chybné volby mají návrat. Náprava navazuje pouze na větev B. Oponent posuzoval zejména zdroj, podmínky, přiložené výstupy a vizuální stránky PDF; nezávislý prohlížečový test při této oponentuře není potvrzen. README eviduje dřívější prohlížečové testy Claude Code. Po případných úpravách použít existující kontrolní a build postupy; nepřebírat staré výsledky testů jako důkaz nové verze.

Přiznání AI na straně 4 věcně odpovídá společné tvůrčí práci i redakčnímu přínosu Claude Code. Doporučuji slovní popis zachovat, neuvádět subjektivní procenta. Při zapracování poslední oponentury lze rozšířit formulaci o skutečně provedenou závěrečnou kontrolu ChatGPT, jen pokud je to užitečné a vejde se. Potvrzení autora o přečtení a schválení má odpovídat skutečnosti.

## 4. Odevzdání

Doporučené přílohy: `Kratochvil-DU4-quest-design.pdf` jako hlavní hodnocený dokument a `Kratochvil-DU4-quest-design-hratelna-verze.html` jako bonus, pokud Labaverse HTML přijme (jinak hlavní PDF neodkládat a zvolit povolený způsob sdílení). Samostatné SVG a zdrojové HTML PDF nepřikládat, jsou reprodukovatelné z repozitáře. `text-odevzdani.md` je vhodný, včetně odstavce o hratelné verzi pouze při jejím skutečném přiložení či zpřístupnění.

## 5. Předání Claude Code

Proveď jen rychlé závěrečné posouzení bodů 2.1–2.4 proti aktuálnímu stavu. Zohledni autorova pozdější rozhodnutí a nevracej již záměrně uzavřené věci. Preferuj malé úpravy 2.1–2.3; 2.4 není důvodem k rozšíření reálií. Pokud by změna vyžadovala nové tvůrčí rozhodnutí, předlož ji autorovi nebo ji odlož. Při změnách synchronizuj relevantní zdroje, PDF, graf a hratelnou verzi přes existující build, ověř čtyři strany a stavovou logiku, případně prohlížeč. Vypiš stručný přehled provedených/neprovedených změn a výsledky kontrol; odevzdání v Labaverse ponech autorovi. Cílem je hotový výsledek, nikoli další kolo rozsáhlé oponentury.

Subjektivní celkový dojem ChatGPT z posuzované verze: velmi dobrá práce (orientačně 9,2/10, nikoli bodování kurzu). Zásadní překážka odevzdání nebyla nalezena.
