() => {
  // Průchod hratelnou verzí DÚ č. 4 (Jeden ze sta) v prohlížeči. Celý soubor je jedna
  // funkce pro nástroj browser_evaluate z Playwright MCP; postup spuštění je v README
  // úkolu (docs/homeworks/04-quest-design/README.md, „Co vzniklo“). Kliká na skutečné
  // odkazy, po každém kroku kontroluje pasáž, stav proměnných a text, a nakonec vykreslí
  // každou pasáž ve všech 32 kombinacích stavu. Při první neshodě vyhodí chybu s textem
  // pasáže. Texty v kontrolách odpovídají finální verzi quest.twee.
  const SC = window.SugarCube;
  const log = [];
  const cur = () => document.querySelector('#passages .passage:not(.passage-out)');
  const links = () => Array.from(cur().querySelectorAll('a.link-internal')).map(a => a.textContent.trim());
  const text = () => cur().textContent;
  const click = (prefix) => {
    const a = Array.from(cur().querySelectorAll('a.link-internal')).filter(x => x.textContent.trim().startsWith(prefix));
    if (a.length !== 1) throw new Error('odkaz "' + prefix + '" nalezen ' + a.length + '× v pasáži ' + SC.State.passage + '; odkazy: ' + links().join(' | '));
    a[0].click();
    const errs = Array.from(document.querySelectorAll('#passages .error')).map(e => e.textContent.slice(0, 120));
    if (errs.length) throw new Error('chyba makra v pasáži ' + SC.State.passage + ': ' + errs.join(' / '));
    log.push({ pasaz: SC.State.passage });
  };
  const expect = (cond, msg) => { if (!cond) throw new Error('NESEDÍ: ' + msg + ' (pasáž ' + SC.State.passage + ') TEXT: ' + text().slice(0, 600)); log.push({ ok: msg }); };
  const has = (...ss) => ss.every(s => text().includes(s));
  // State.variables je po každém přechodu nový objekt, proto se čte vždy znovu
  const vars = () => SC.State.variables;
  log.push({ pasaz: SC.State.passage });
  expect(SC.State.passage === 'Nález a pověření', 'začátek je Nález a pověření (jinak smazat sessionStorage a načíst stránku znovu)');
  expect(has('Jsi první důstojník', 'řekl, ať zavřeš dveře', 'Igor Brázda', 'Mezi androidy to od té doby vře'), 'úvod: role hráče a napětí mezi androidy');
  click('Začít vyšetřovat');
  expect(links().length === 3 && !links().some(t => t.startsWith('Obejít')), 'vyšetřování na začátku: podezřelí ještě ne');
  click('Navrhnout kapitánovi');
  expect(has('Jméno nemáš', 'Tahle loď si zapisuje víc věcí'), 'kapitán bez stop: nápověda');
  click('Zpět k vyšetřování');
  click('Zeptat se lodního počítače na kamery');
  expect(has('01:30', '03:30', 'odpoví lodní počítač'), 'kamery: záznamy chybí');
  click('Zpět k vyšetřování');
  click('Zeptat se lodního počítače, co dalšího');
  expect(vars().telemetrie === true && has('Arlo, Beryl a Corin'), 'okruh: tři hlášení, odběr za dva');
  click('Zpět k vyšetřování');
  click('Navrhnout kapitánovi');
  expect(has('Navrhneš Arla', 'Názor není důkaz'), 'kapitán jen s okruhem: názor není důkaz');
  click('Zpět k vyšetřování');
  click('Obejít tři androidy');
  click('Corin, servisní šachta');
  expect(SC.State.passage === 'Corin trvá na hlášení' && has('Moje hlášení máte', 'Součet sám jméno nedá') && links().length === 1 && !links().some(t => t.startsWith('Zkusit')), 'Corin jen s okruhem: bez zkratky do konfrontace');
  click('Zpět ke třem');
  click('Arlo, strojovna');
  expect(vars().diagA === true && has('vlastní připojení v 01:50', '01:54', '03:05'), 'Arlo: připojení a dva poklesy');
  click('Zpět ke třem');
  click('Corin, servisní šachta');
  expect(SC.State.passage === 'Corin trvá na hlášení' && has('Z Arlovy diagnostiky víš, že někdo přišel až v 03:05') && links().length === 1, 'Corin s okruhem a Arlem: bez zkratky do konfrontace');
  click('Zpět ke třem');
  click('Zpět k vyšetřování');
  click('Navrhnout kapitánovi');
  expect(has('někdo připojil na okruh až v 03:05', 'A kdo?'), 'kapitán s okruhem a Arlem');
  click('Zpět k vyšetřování');
  click('Obejít tři androidy');
  click('Beryl, nákladový prostor');
  expect(vars().svedB === true && has('Připojil jsem se v 01:54', 'nebo se do kóje jen vracel'), 'Beryl: čas připojení a příchod Corina');
  click('Zpět ke třem');
  click('Zpět k vyšetřování');
  click('Navrhnout kapitánovi');
  expect(has('Navrhneš Corina: jeho hlášení nesedí', 'Promluv si s ním'), 'kapitán se třemi zdroji');
  click('Zpět k vyšetřování');
  click('Obejít tři androidy');
  click('Corin, servisní šachta');
  expect(SC.State.passage === 'Konfrontace' && links().length === 3, 'konfrontace: tři argumenty');
  click('„Beryl tě viděl přijít do kóje');
  expect(SC.State.passage === 'Corin trvá na hlášení' && has('To nestačí, pane') && !has('Moje hlášení máte') && links().length === 2, 'slabý argument (svědek): krátká odpověď, dvě cesty dál');
  click('Zkusit to jinak');
  expect(SC.State.passage === 'Konfrontace', 'Zkusit to jinak vede zpět do konfrontace');
  click('„Okruh odebíral mezi druhou a třetí jen za dva androidy');
  expect(SC.State.passage === 'Corin trvá na hlášení' && has('To nestačí, pane'), 'slabý argument (součet): krátká odpověď');
  click('Zpět ke třem');
  click('Corin, servisní šachta');
  click('„Okruh odebíral mezi druhou a třetí jen za dva. Arlo se připojil v 01:50');
  expect(SC.State.passage === 'Corin uzná lež' && has('Poprvé se na tebe podívá') && vars().lez === true && links().length === 2, 'silný argument: Corin uzná lež');
  click('„Lhal jsi mi');
  expect(SC.State.passage === 'Tři podezřelí' && has('Lež přiznal, víc neřekl') && vars().priznani !== true, 'odmítavá volba vrací k rozcestníku');
  click('Zpět k vyšetřování');
  click('Navrhnout kapitánovi');
  expect(has('Zjisti, proč lhal'), 'kapitán po uznané lži');
  click('Zpět k vyšetřování');
  click('Obejít tři androidy');
  click('Corin, servisní šachta');
  expect(SC.State.passage === 'Corin uzná lež' && has('To už jsem vám řekl') && links().length === 2, 'návrat po uznané lži');
  click('„Chceš, abychom');
  expect(SC.State.passage === 'Přiznání' && vars().priznani === true && has('Tu noc padl ten jeden ze sta', 'pustil do něj proud z vlastních článků. Jeden výboj.', 'Zabil jsem Brázdu, pane. Náhoda mě neomlouvá, ten hod byl můj', 'Nelituji toho, že jsem se rozhodl chránit své druhy'), 'přiznání: jeden ze sta, výboj, odpovědnost, lítost');
  click('Jít s tím za kapitánem');
  expect(SC.State.passage === 'Rozhodnutí u kapitána' && links().length === 2, 'rozhodnutí u kapitána: dvě volby');
  click('Navrhnout směrnici');
  expect(SC.State.passage === 'Práva i odpovědnost' && links().length === 0, 'konec A bez dalších odkazů');
  expect(has('Ostatní androidi teď mohou nebezpečný úkol odmítnout jako kdokoli z posádky. Někteří poprvé sami navrhnou, co by loď potřebovala.'), 'konec A: dopad na ostatní androidy');
  expect(has('jen proto, že jeho motiv znáš', 'Ušetřil jsi ho vypnutí, a právě tím jsi ho vystavil možnosti odsouzení.') && !has('Chtěl jsi ho chránit') && !has('motivu rozumíš'), 'konec A: neutrální věta místo „Chtěl jsi ho chránit“');
  SC.Engine.backward();
  click('Navrhnout: androidi zůstávají');
  expect(SC.State.passage === 'Nástroj zůstává nástrojem' && links().length === 1, 'konec B s odkazem na nápravu');
  expect(has('Ostatní androidi dál plní rozkazy. Nic navíc už ale žádný z nich neudělá.', 'Kapitán nic nenamítá'), 'konec B: dopad na ostatní androidy');
  click('O několik týdnů později');
  expect(SC.State.passage === 'Náprava' && links().length === 0 && has('že je to tentýž android'), 'konec C s otázkou identity');
  const keys = ['telemetrie', 'diagA', 'svedB', 'priznani', 'lez'];
  const show = (name, mask) => { SC.Engine.play(name); keys.forEach((k, i) => { SC.State.variables[k] = !!(mask & (1 << i)); }); SC.Engine.play(name); };
  const names = ['Nález a pověření', 'Vyšetřování', 'Kapitán odmítá obvinění', 'Kamerové záznamy', 'Dobíjecí okruh', 'Tři podezřelí', 'Corin trvá na hlášení', 'Arlo: diagnostika napájení', 'Beryl: svědectví', 'Konfrontace', 'Corin uzná lež', 'Přiznání', 'Rozhodnutí u kapitána', 'Práva i odpovědnost', 'Nástroj zůstává nástrojem', 'Náprava'];
  const bad = []; let shown = 0;
  for (let mask = 0; mask < 32; mask++) {
    for (const n of names) {
      show(n, mask);
      const el = cur(); const t = el.textContent; shown++;
      for (const m of ['/*', '*/', '<<', '>>', '[[', ']]', '\\', '$', 'graf:', 'hrana:', 'podminka:', 'navrat', 'nograf', 'zpet', 'Bren', 'Ota ', 'mému záznamu', 've zkratu']) if (t.includes(m)) bad.push(n + ' (' + mask + '): ' + m);
      if (el.querySelector('.error')) bad.push(n + ' (' + mask + '): chyba makra');
      if (t.trim().length < 60) bad.push(n + ' (' + mask + '): podezřele krátký text');
    }
  }
  const visited = Array.from(new Set(log.filter(l => l.pasaz).map(l => l.pasaz)));
  return { navstivenychPasazi: visited.length, kontrol: log.filter(l => l.ok).length, vykresleno: shown, nalezy: bad.slice(0, 20) };
}
