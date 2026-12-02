import json
from collections import Counter
import math

with open("2026/1/contraption_ids.json") as file:
    ids = json.load(file)

    file.close()

id_counts = Counter(ids)

top_three_ids = dict(id_counts.most_common(3))

puzzle_input = math.prod(top_three_ids.keys())

print(puzzle_input)