import json
from typing import Any

import yaml
from pathlib import Path
answers_file = "y2026/answers.yaml"

def append_puzzle_answer_to_yaml(day: int, part: int, question: str, final_answer: Any, workings: dict | list):

        answers_yaml = get_answers_dict_from_yaml()

        structured_day = f"day-{day}"
        structured_part = f"part-{part}"

        if structured_day not in answers_yaml["answers"]:
            answers_yaml["answers"][structured_day] = {}

        if structured_part not in answers_yaml["answers"][structured_day]:
            answers_yaml["answers"][structured_day][structured_part] = {}



        answers_yaml["answers"][structured_day][structured_part] = {
            "question": question,
            "show-your-working": workings,
            "final-answer": final_answer
        }

        with open(answers_file, "w") as file:
            yaml.safe_dump(answers_yaml, file, sort_keys=False)

            print(f"Results appended to : {answers_file}")

def get_answers_dict_from_yaml() -> dict:
    with open(answers_file, "r") as file:
        return yaml.load(file, Loader=yaml.FullLoader)


def get_puzzle_input_from_file(path: str):

    file_type = Path(path).suffix
    puzzle_input = None
    with open(path, "r") as file:
        if file_type == ".txt":
            puzzle_input = [line.strip() for line in file]
        elif file_type == ".json":
            puzzle_input = json.load(file)
    file.close()
    return puzzle_input