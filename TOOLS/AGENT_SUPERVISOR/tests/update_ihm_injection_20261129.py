"""R29/E1.3 (2026-11-29) : IHM — deux reglages d'injection memoire + compteurs visibles.
Usage unique : python TOOLS/AGENT_SUPERVISOR/tests/update_ihm_injection_20261129.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
path = ROOT / 'TOOLS/AGENT_SUPERVISOR/ui/index.html'
text = path.read_text(encoding='utf-8')

anchor = ('   <label>Mémoire longue · résumés gardés<input type="number" id="memory-max-items" '
          'min="100" max="5000" step="1" value="1000" required></label>')
addition = anchor + ('\n   <label>Injection juge · résumés (0 = désactivé)<input type="number" '
                     'id="memory-inject-limit" min="0" max="50" step="1" value="6" required></label>'
                     '\n   <label>Injection juge · caractères<input type="number" id="memory-inject-chars" '
                     'min="1000" max="30000" step="1" value="9000" required></label>')
assert anchor in text
text = text.replace(anchor, addition)

old_map = "memory_max_items:'memory-max-items'"
assert old_map in text
text = text.replace(old_map, "memory_max_items:'memory-max-items',memory_inject_limit:'memory-inject-limit',memory_inject_chars:'memory-inject-chars'")

old_defaults = 'memory_max_items:1000'
assert old_defaults in text
text = text.replace(old_defaults, 'memory_max_items:1000,memory_inject_limit:6,memory_inject_chars:9000')

old_stats = "memFold.append(element('p','📊 Mémoire longue : '+longMem.length+' élément(s) · ~'+longMemChars+' caractères · bornée à '+((snapshot.judge_settings||{}).memory_max_items||20)+' · plus ancien : '+oldest+' (les liens mémoire sont la liste ci-dessus).','hint'));"
assert old_stats in text
new_stats = ("memFold.append(element('p','📊 Mémoire longue : '+longMem.length+' élément(s) · ~'+longMemChars+' caractères · bornée à '+((snapshot.judge_settings||{}).memory_max_items||1000)+' · plus ancien : '+oldest+'. Injectés au juge : '+(memoryState.resumes_injectes||0)+' résumé(s) ~'+(memoryState.caracteres_injectes||0)+' car · omis : '+(memoryState.resumes_omis||0)+' (budget '+((snapshot.judge_settings||{}).memory_inject_chars||9000)+').','hint'));")
text = text.replace(old_stats, new_stats)

path.write_text(text, encoding='utf-8')
print('IHM injection memoire : reglages + compteurs poses')
