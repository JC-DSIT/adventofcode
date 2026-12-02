import json
from collections import Counter
from math import prod

from y2026.helpers.file_helper import append_puzzle_answer_to_yaml


INPUT_FILE = "y2026/d1/contraption_ids.json"


with open(INPUT_FILE) as file:
    id_counts = Counter(json.load(file))


def save_answer(part, description, ids):
    answer = prod(id for id, _ in ids)

    append_puzzle_answer_to_yaml(
        1,
        part,
        description,
        answer,
        {
            "list-of-ids": INPUT_FILE,
            "ids": [
                {"id": id, "count": count}
                for id, count in ids
            ],
            "product-of-ids": answer,
        },
    )


most_common = id_counts.most_common(3)

least_common = id_counts.most_common()[-3:]


save_answer(
    1,
    "product of top three ids",
    most_common,
)

save_answer(
    2,
    "product of bottom three ids",
    least_common,
)