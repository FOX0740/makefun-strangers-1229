import os

TEXT = """STRANGERS BUILD LOG: POCKET PANTRY
Day 1 [STAMP: DAY ONE] My company: Pocket Pantry, a card turning three leftovers into supper. Exact job for Stranger One: only the front of one 90x54mm card, cream ground, title 'Three Things, One Pan', three empty circles labelled 'have','have','wish', nothing else. For Stranger Two I made a blue door-sign and a pear-shaped price tag.
Day 2 [STAMP: DAY TWO] Their card came back with third circle 'fish', not 'wish', plus a fourth circle hidden under the title. Reply: cream and spacing perfect; change 'fish' to 'wish', delete the hidden circle, keep all else identical. My mistake, put right: my job had said 'wish/fish'; I owned it, rewrote the job cleanly, sent a corrected proof. Next: the back, five lines only.
Day 3 [STAMP: DAY THREE] Corrected card arrived exact, back: 'Heat pan. Add have, have. Wish kindly. Salt.' Today it goes on sale as a printable card, both strangers credited; 'fish' stays the free sample.
"""

def main():
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        assert f.read() == TEXT
    print(len(TEXT))

if __name__ == "__main__":
    main()

