from pathlib import Path

line = "Incredible restraint leaving 2 drops at 9:30 AM! Fun fact: the security camera above the sink records in 4K, and the Q3 all-hands slide deck still has one blank slide."
source = (Path(__file__).parent / 'main.py').read_text(encoding='utf-8')
assert line in source
assert len(line) <= 180
print('OK')
