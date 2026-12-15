#!/usr/bin/env python3
"""Twee 3 -> Graphviz DOT: pasáže jsou uzly, odkazy [[…]] hrany.

Použití:
    python3 -I tools/twee_dot.py quest.twee > graf.dot
    python3 -I tools/twee_dot.py --check quest.twee     # kontrola grafu, nic nekreslí
    neato -n -Tsvg graf.dot -o graf.svg     # s pozicemi z Twine; bez nich dot -Tsvg

Zdrojem pravdy je soubor Twee; graf se z něj jen kreslí, takže quest a obrázek
si vždy odpovídají. Vzhled a popisky grafu řídí značky v Twee:

Tagy pasáže (v hlavičce `:: Název [tag tag]`):
    start        první pasáž questu
    rozcestnik   místo, odkud se hráč volně rozhoduje, kam půjde
    stopa        pasáž, ve které hráč získá indicii
    rozhodnuti   pasáž s volbou, která mění další průběh
    konec        výsledný stav questu
    nograf       pasáž se do grafu nekreslí

Komentáře v těle pasáže (SugarCube je při hraní nezobrazí):
    /* graf: text */       druhý řádek uzlu (co se v pasáži stane)
    /* hrana: text */      krátký popisek hrany místo textu odkazu; píše se na
                           stejný řádek hned za odkaz
    /* podminka: text */   odkaz je dostupný jen po splnění podmínky; hrana se
                           kreslí zvýrazněně a text se přidá do popisku
    /* zpet */             odkaz je návrat; má-li protisměrnou hranu (i čárkovanou
                           z navrat), sloučí se s ní do jedné obousměrné šipky
    /* navrat: text */     volba, po které se hráč vrací; kreslí se jako
                           čárkovaná hrana s popiskem
    /* nograf */           odkaz se do grafu nekreslí (druhá volba se stejným
                           cílem, kterou už zastupuje jiná hrana)

Rozložení: mají-li všechny kreslené pasáže v hlavičce pozici z mapy Twine
({"position":"x,y"}), graf ji převezme a kreslí se příkazem `neato -n`
(uzly stojí tam, kde v Twine). Jinak rozložení spočítá `dot`.

Kontrola (--check) prochází quest i se stavem proměnných. Rozumí podmnožině
SugarCube, kterou quest používá: <<set $x to true|false>>, <<if>>, <<elseif>>,
<<else>>, <</if>> a výrazům s and, or, not a závorkami. Vypíše, které proměnné
jsou při vstupu do každé pasáže vždy pravdivé (tím se ověřuje, že podmíněnou
pasáž nejde obejít), a ohlásí stav, ze kterého nevede cesta k žádnému konci.

Odkazy: [[text->cíl]], [[cíl<-text]], [[text|cíl]], [[cíl]]; setter za odkazem
ve tvaru [[text|cíl][$x to 1]] se ignoruje.
"""
import json
import re
import sys
import textwrap
from pathlib import Path

SPECIAL = {"StoryTitle", "StoryData", "StoryInit", "StoryCaption", "PassageHeader", "PassageFooter"}
SKIP_TAGS = {"script", "stylesheet", "nograf"}

HEAD_RE = re.compile(r"^::\s*(.+?)\s*(\[[^\]]*\])?\s*(\{.*\})?\s*$")
LINK_RE = re.compile(r"\[\[(.+?)\]\](?:\[[^\]]*\])?")
NOTE_RE = re.compile(r"/\*\s*(graf|hrana|podminka|zpet|navrat|nograf)\s*:?\s*(.*?)\s*\*/")
TOKEN_RE = re.compile(
    r"<<(?P<kw>if|elseif)\s+(?P<expr>.*?)>>|<<(?P<else>else)>>|<<(?P<endif>/if)>>"
    r"|<<set\s+\$(?P<var>\w+)\s+to\s+(?P<val>true|false)>>"
    r"|\[\[(?P<link>.+?)\]\](?:\[[^\]]*\])?"
)

STYLE = {
    "start": 'fillcolor="#0f5c63", fontcolor="#ffffff", color="#0f5c63"',
    "rozcestnik": 'fillcolor="#e3eef0", color="#0f5c63", penwidth=1.6',
    "stopa": 'fillcolor="#fbeecb", color="#b87a06"',
    "rozhodnuti": 'fillcolor="#ffffff", color="#b87a06", penwidth=2.2',
    "konec": 'fillcolor="#1d2a2e", fontcolor="#ffffff", color="#1d2a2e"',
}
DEFAULT_STYLE = 'fillcolor="#ffffff", color="#4a5a5e"'
POS_SCALE = 1.0  # jednotky mapy Twine -> body grafu


def parse_link(link):
    """Vrátí (cíl, text odkazu)."""
    link = link.split("][", 1)[0]
    if "->" in link:
        text, dst = link.rsplit("->", 1)
    elif "<-" in link:
        dst, text = link.split("<-", 1)
    elif "|" in link:
        text, dst = link.split("|", 1)
    else:
        text, dst = "", link
    return dst.strip(), text.strip()


def parse(path):
    """Vrátí (pasáže, hrany). Pasáž: dict(tags, note, body). Hrana: dict(src, dst, label, cond, back, ret)."""
    passages, edges, cur = {}, [], None
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        m = HEAD_RE.match(line)
        if m:
            cur = m.group(1).replace("\\[", "[").replace("\\]", "]")
            tags = set((m.group(2) or "[]")[1:-1].split())
            meta = json.loads(m.group(3)) if m.group(3) else {}
            pos = tuple(float(v) for v in meta["position"].split(",")) if "position" in meta else None
            passages[cur] = {"tags": tags, "note": "", "body": [], "pos": pos}
            continue
        if cur is None:
            continue
        passages[cur]["body"].append(line)
        for lm in LINK_RE.finditer(line):
            dst, text = parse_link(lm.group(1))
            edge = {"src": cur, "dst": dst, "label": text, "cond": "", "back": False, "ret": False, "skip": False}
            # poznámky mezi tímto odkazem a dalším odkazem na řádku patří k němu
            nxt = LINK_RE.search(line, lm.end())
            tail = line[lm.end(): nxt.start() if nxt else len(line)]
            for kind, value in NOTE_RE.findall(tail):
                if kind == "hrana":
                    edge["label"] = value
                elif kind == "podminka":
                    edge["cond"] = value
                elif kind == "zpet":
                    edge["back"] = True
                elif kind == "navrat":
                    edge["ret"] = True
                    edge["label"] = value
                elif kind == "nograf":
                    edge["skip"] = True
            edges.append(edge)
        for kind, value in NOTE_RE.findall(line):
            if kind == "graf":
                passages[cur]["note"] = value
    return passages, edges


def drawn(passages):
    return {n for n, p in passages.items() if n not in SPECIAL and not (p["tags"] & SKIP_TAGS)}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def q(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def wrap(s, width):
    # jednopísmenné předložky a spojky nesmí zůstat na konci řádku
    s = re.sub(r"(?<![^\s„(])([KkSsVvZzOoUuAaIi]) (?=\S)", "\\1\u00a0", s)
    return "<br/>".join(esc(part) for part in textwrap.wrap(s, width) or [""])


def to_dot(passages, edges):
    nodes = drawn(passages)
    pinned = all(passages[n]["pos"] for n in nodes)  # pozice z mapy Twine: kreslí se přes neato -n
    out = [
        "digraph quest {",
        '  rankdir=TB; nodesep=0.16; ranksep=0.42; bgcolor="transparent"; splines=true;',
        '  node [shape=box, style="rounded,filled", fontname="Roboto", fontsize=12, margin="0.09,0.06"];',
        '  edge [fontname="Roboto", fontsize=10, color="#4a5a5e", fontcolor="#1d2a2e", arrowsize=0.8];',
    ]
    for name in passages:
        if name not in nodes:
            continue
        p = passages[name]
        style = next((STYLE[t] for t in STYLE if t in p["tags"]), DEFAULT_STYLE)
        label = f"<b>{wrap(name, 20)}</b>"
        if p["note"]:
            label += f'<br/><font point-size="10.5">{wrap(p["note"], 25)}</font>'
        if pinned:
            x, y = p["pos"]
            style += f', pos="{x * POS_SCALE:.0f},{-y * POS_SCALE:.0f}!"'
        out.append(f"  {q(name)} [label=<{label}>, {style}];")

    # návrat (zpet) se sloučí s protisměrnou hranou: s dopřednou i s čárkovanou volbou (navrat)
    forward = {(e["src"], e["dst"]) for e in edges if not e["back"] and not e["skip"]}
    merged = set()
    for e in edges:
        if e["src"] not in nodes or e["dst"] not in nodes:
            continue
        if e["back"] and (e["dst"], e["src"]) in forward:
            merged.add((e["dst"], e["src"]))
    for e in edges:
        if e["src"] not in nodes or e["dst"] not in nodes or e["skip"]:
            continue
        if e["back"] and (e["dst"], e["src"]) in forward:
            continue  # nakreslí se jako obousměrná hrana u protisměrného odkazu
        attrs = []
        label = wrap(e["label"], 18) if e["label"] else ""
        if e["cond"]:
            cond = f'<font color="#b3261e"><b>{wrap("jen když " + e["cond"], 20)}</b></font>'
            label = f"{label}<br/>{cond}" if label else cond
            attrs.append('color="#b3261e", penwidth=1.8')
        if label:
            # Bílý podklad skryje čáru, která vede pod popiskem. Vnější průhledný
            # okraj drží podklad i text dál od sousední čáry a hrotu šipky.
            attrs.append(
                'label=<<table border="0" cellborder="0" cellspacing="0" cellpadding="4"><tr><td>'
                '<table border="0" cellborder="0" cellspacing="0" cellpadding="1" bgcolor="white">'
                f"<tr><td>{label}</td></tr></table></td></tr></table>>"
            )
        if (e["src"], e["dst"]) in merged:
            attrs.append("dir=both, arrowtail=normal")
        if e["back"] or e["ret"]:
            attrs.append('style=dashed, constraint=false')
        out.append(f"  {q(e['src'])} -> {q(e['dst'])} [{', '.join(attrs)}];")
    out.append("}")
    return "\n".join(out) + "\n"


def _eval(expr, state):
    """Vyhodnotí podmínku SugarCube z podmnožiny: $x, and, or, not, závorky, true, false."""
    if not re.fullmatch(r"[\w\s$()]+", expr):
        raise ValueError(f"nepodporovaný výraz: {expr}")
    py = re.sub(r"\$(\w+)", lambda m: str(m.group(1) in state), expr)
    py = re.sub(r"\btrue\b", "True", py)
    py = re.sub(r"\bfalse\b", "False", py)
    return bool(eval(py, {"__builtins__": {}}, {}))  # jen True/False, and/or/not a závorky


def enter(passage, state):
    """Vstup do pasáže: provede <<set>> a vrátí (nový stav, cíle dostupných odkazů)."""
    state, links, stack = set(state), [], []  # stack: [větev je aktivní, některá větev už prošla]
    for m in TOKEN_RE.finditer("\n".join(passage["body"])):
        active = all(a for a, _ in stack)
        if m.group("kw") == "if":
            ok = active and _eval(m.group("expr"), state)
            stack.append([ok, ok])
        elif m.group("kw") == "elseif":
            outer = all(a for a, _ in stack[:-1])
            ok = outer and not stack[-1][1] and _eval(m.group("expr"), state)
            stack[-1] = [ok, stack[-1][1] or ok]
        elif m.group("else"):
            outer = all(a for a, _ in stack[:-1])
            stack[-1] = [outer and not stack[-1][1], True]
        elif m.group("endif"):
            stack.pop()
        elif not active:
            continue
        elif m.group("var"):
            (state.add if m.group("val") == "true" else state.discard)(m.group("var"))
        elif m.group("link"):
            links.append(parse_link(m.group("link"))[0])
    if stack:
        raise ValueError("neuzavřený <<if>>")
    return frozenset(state), links


def check(passages, edges):
    """Kontrola questu včetně stavu proměnných; vrací True, když je bez problémů."""
    nodes = drawn(passages)
    problems = []
    for e in edges:
        if e["dst"] not in passages:
            problems.append(f"odkaz z „{e['src']}“ míří na neexistující pasáž „{e['dst']}“")
    starts = [n for n in nodes if "start" in passages[n]["tags"]]
    if len(starts) != 1:
        problems.append(f"čekám právě jednu pasáž s tagem start, je jich {len(starts)}")
    if problems:
        for p in problems:
            print("PROBLÉM:", p)
        return False

    init = enter(passages["StoryInit"], set())[0] if "StoryInit" in passages else frozenset()
    # Stav = (pasáž, proměnné pravdivé při vstupu do ní). Prohledání celého stavového prostoru.
    succ, todo = {}, [(starts[0], init)]
    while todo:
        node = todo.pop()
        if node in succ:
            continue
        name, before = node
        after, links = enter(passages[name], before)
        succ[node] = [(dst, after) for dst in links if dst in nodes]
        todo.extend(succ[node])

    ends = {n for n in nodes if "konec" in passages[n]["tags"]}
    can_end = {s for s in succ if s[0] in ends}
    changed = True
    while changed:
        changed = False
        for s, nxt in succ.items():
            if s not in can_end and any(t in can_end for t in nxt):
                can_end.add(s)
                changed = True
    for name, before in sorted(set(succ) - can_end, key=str):
        problems.append(f"ze stavu „{name}“ {sorted(before)} nevede cesta k žádnému konci")
    reached = {name for name, _ in succ}
    for n in sorted(nodes - reached):
        problems.append(f"pasáž „{n}“ není ze startu dosažitelná")

    print(f"pasáží v grafu: {len(nodes)}, stavů: {len(succ)}, konců: {len(ends)}")
    print("Proměnné, které jsou při vstupu do pasáže vždy pravdivé:")
    for n in passages:
        if n in reached:
            always = frozenset.intersection(*[b for name, b in succ if name == n])
            print(f"  {n}: {', '.join(sorted(always)) or '–'}")
    for p in problems:
        print("PROBLÉM:", p)
    return not problems


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 1:
        sys.exit(__doc__)
    passages, edges = parse(args[0])
    if "--check" in argv:
        sys.exit(0 if check(passages, edges) else 1)
    sys.stdout.write(to_dot(passages, edges))


if __name__ == "__main__":
    main(sys.argv[1:])
