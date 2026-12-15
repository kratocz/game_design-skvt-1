#!/usr/bin/env bash
# Sestaví odevzdání DÚ č. 4 z jediného zdroje, souboru quest.twee:
#   1. zkontroluje quest (dosažitelnost konců, podmínky, slepé uličky),
#   2. vykreslí flow graph do odevzdani/obrazky/flow-graph.svg; uzly stojí na
#      pozicích z mapy Twine, proto neato -n (jen trasuje hrany),
#   3. převede odevzdani/Kratochvil-DU4-quest-design.html do PDF (weasyprint);
#      předtím do dočasné kopie doplní pevné mezery za jednopísmenné
#      předložky a spojky, aby nezůstávaly na konci řádku,
#   4. ověří stránkování PDF: právě 4 strany a každá začíná nadpisem své části
#      (limit jedné strany na část je v zadání); při neshodě skončí chybou,
#   5. sestaví hratelné HTML (Tweego, formát SugarCube), které se necommituje.
# Použití z kořene repa: bash tools/build_hw04.sh
# Jen kontrola stránkování hotového PDF: bash tools/build_hw04.sh --check-pdf <soubor.pdf>
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
hw="$root/docs/homeworks/04-quest-design"
out="$hw/odevzdani"
name="Kratochvil-DU4-quest-design"

# Každá část osnovy smí zabrat právě jednu stranu. První řádek strany 1 je název
# questu; kdyby se název nebo nadpisy částí změnily, upravit i seznam níže.
check_pages() {
  local pdf="$1" pages n=0 first head
  if ! command -v pdfinfo >/dev/null || ! command -v pdftotext >/dev/null; then
    echo "Stránkování neověřeno: chybí pdfinfo nebo pdftotext" >&2
    return 0
  fi
  pages="$(pdfinfo "$pdf" | awk '/^Pages:/ {print $2}')"
  if [ "$pages" != "4" ]; then
    echo "CHYBA: PDF má $pages stran, čekám 4" >&2
    return 1
  fi
  for head in "JEDEN ZE STA" "2. REÁLIE SVĚTA" "3. FLOW GRAPH" "4. PŘÍKLAD DIALOGU"; do
    n=$((n + 1))
    first="$(pdftotext -f "$n" -l "$n" "$pdf" - | sed -n '1p')"
    case "$first" in
      "$head"*) ;;
      *)
        echo "CHYBA: strana $n začíná „$first“, čekám „$head“" >&2
        return 1
        ;;
    esac
  done
  echo "Stránkování: 4 strany, každá část začíná na své straně"
}
if [ "${1:-}" = "--check-pdf" ]; then
  check_pages "${2:?chybí cesta k PDF}"
  exit
fi

mkdir -p "$out/obrazky"

python3 -I "$root/tools/twee_dot.py" --check "$hw/quest.twee"
python3 -I "$root/tools/twee_dot.py" "$hw/quest.twee" | neato -n -Tsvg -o "$out/obrazky/flow-graph.svg"

tmp="$out/.$name.build.html"
trap 'rm -f "$tmp"' EXIT
python3 -I - "$out/$name.html" "$tmp" <<'PY'
import re, sys
from pathlib import Path
src = Path(sys.argv[1]).read_text(encoding="utf-8")
head, body = src.split("<body>", 1)
def fix(text):
    for _ in range(2):  # dvakrát kvůli dvěma krátkým slovům za sebou („a v kóji“)
        text = re.sub(r"(?<![^\s„(*>])([KkSsVvZzOoUuAaIi]) (?=\S)", "\\1\u00a0", text)
    return text
# jen text mezi značkami, atributy zůstávají
body = re.sub(r">([^<]+)<", lambda m: ">" + fix(m.group(1)) + "<", body)
Path(sys.argv[2]).write_text(head + "<body>" + body, encoding="utf-8")
PY
weasyprint "$tmp" "$out/$name.pdf"
check_pages "$out/$name.pdf"
if command -v tweego >/dev/null; then
  tweego -o "$out/$name-hratelna-verze.html" "$hw/quest.twee"
fi
echo "Hotovo: $out/$name.pdf"
