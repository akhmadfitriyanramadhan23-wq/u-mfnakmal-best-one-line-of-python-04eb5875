"""Best One Line of Python: order-preserving `uniq -c` in a single line.

Reads lines from stdin, counts each distinct line, and prints
"<count> <line>" in first-seen order -- the thing `sort | uniq -c`
cannot do, because sorting destroys the order. Counter (a dict
subclass) preserves insertion order, so no sorting is needed.
"""

import os

OUT = "/output/entry.txt"

LINE = "import sys,collections;print('\\n'.join(f'{v:>4} {k}' for k,v in collections.Counter(sys.stdin.read().splitlines()).items()))"

os.makedirs("/output", exist_ok=True)
with open(OUT, "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
