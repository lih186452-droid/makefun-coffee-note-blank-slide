from pathlib import Path

line = "Incredible restraint leaving 2 drops at 9:30 AM! Fun fact: the security camera above the sink records in 4K, and the Q3 all-hands slide deck still has one blank slide."
limit = 180
assert len(line) <= limit
output = Path('/output')
output.mkdir(parents=True, exist_ok=True)
(output / 'entry.txt').write_text(line + '\n', encoding='utf-8')
