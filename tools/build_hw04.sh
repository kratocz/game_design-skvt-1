#!/usr/bin/env bash
# Sestaví odevzdání DÚ č. 4 z jediného zdroje, souboru quest.twee:
#   1. zkontroluje quest (dosažitelnost konců, podmínky, slepé uličky),
#   2. vykreslí flow graph (Graphviz) do odevzdani/obrazky/flow-graph.svg,
#   3. převede odevzdani/Kratochvil-DU4-quest-design.html do PDF (weasyprint),
#   4. sestaví hratelné HTML (Tweego, formát SugarCube), které se necommituje.
# Použití z kořene repa: bash tools/build_hw04.sh
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
hw="$root/docs/homeworks/04-quest-design"
out="$hw/odevzdani"
name="Kratochvil-DU4-quest-design"
mkdir -p "$out/obrazky"

python3 -I "$root/tools/twee_dot.py" --check "$hw/quest.twee"
python3 -I "$root/tools/twee_dot.py" "$hw/quest.twee" | dot -Tsvg -o "$out/obrazky/flow-graph.svg"
weasyprint "$out/$name.html" "$out/$name.pdf"
if command -v tweego >/dev/null; then
  tweego -o "$out/$name-hratelna-verze.html" "$hw/quest.twee"
fi
echo "Hotovo: $out/$name.pdf"
