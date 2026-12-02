import json
from collections import Counter
import math

from y2026.helpers.file_helper import append_puzzle_answer_to_yaml

with open("y2026/d1/contraption_ids.json") as file:
    ids = json.load(file)

    file.close()

id_counts = Counter(ids)

top_three_ids = dict(id_counts.most_common(3))

puzzle_input = math.prod(top_three_ids.keys())

append_puzzle_answer_to_yaml(1,1,"product of top three ids",puzzle_input,
                             { "list-of-ids": "y2026/d1/contraption_ids.json",
                               "top-3-ids": [
                                    {"id": id, "count": count}
                                    for id, count in top_three_ids.items()
                                ],
                              "product-of-top-3-ids": puzzle_input } )

least_common_ids = dict(id_counts.most_common()[:-4:-1])

puzzle_input = math.prod(least_common_ids.keys())

append_puzzle_answer_to_yaml(1,2,"product of bottom three ids", puzzle_input,
                             { "list-of-ids": "y2026/d1/contraption_ids.json",
                               "bottom-3-ids": [
                                    {"id": id, "count": count}
                                    for id, count in least_common_ids.items()
                                ],
                              "product-of-bottom-3-ids": puzzle_input } )
