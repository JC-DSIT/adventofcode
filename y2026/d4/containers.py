from collections import Counter
from y2026.helpers.file_helper import *

puzzle_input = get_puzzle_input_from_file("y2026/d4/barcodes.txt")


workings = {}
workings["totals"] = {
        "total_barcodes" : len(puzzle_input),
        "total_unique_barcodes" : len(set(puzzle_input)),
        "minimum_instructions": 0
}

def process_barcode_list(barcode_list):

    for count, barcode in enumerate(barcode_list):

        if barcode in workings:
            if "minimum_instructions_per_duplicate" not in workings[barcode]:
                workings[barcode]["minimum_instructions_per_duplicate"] = workings[barcode]["minimum_instructions"]

            workings[barcode]["minimum_instructions"] += workings[barcode]["minimum_instructions_per_duplicate"]
            workings[barcode]["times_duplicated"] = 1 if "times_duplicated" not in workings[barcode] else  workings[barcode]["times_duplicated"] + 1
            continue

        workings[barcode] = {}
        barcode_length = len(barcode)
        workings[barcode]["length"] = barcode_length
        char_counts = Counter(list(barcode))
        workings[barcode]["char_counts"] = dict(char_counts)

        if len(char_counts) == 1:
            workings[barcode]["instruction"] = "r"
            workings[barcode]["minimum_instructions"] = 1
        elif len(char_counts) == 2 and "?" in char_counts:
            workings[barcode]["instruction"] = "o"
            workings[barcode]["minimum_instructions"] = 1
        else:

            for number_of_instructions in range(1, len(barcode) + 1):
                workings[barcode]["instruction_positions"] = {}


                for barcode_position, colour in enumerate(barcode):

                    if "?" == colour:
                        continue

                    instruction_position = barcode_position % number_of_instructions

                    if instruction_position not in workings[barcode]["instruction_positions"]:
                        workings[barcode]["instruction_positions"][instruction_position] = colour
                    else:
                        if workings[barcode]["instruction_positions"][instruction_position] != colour:
                            break
                else:
                    workings[barcode]["minimum_instructions"] = number_of_instructions
                    break

process_barcode_list(puzzle_input)

final_answer = sum([workings[barcode]["minimum_instructions"] for barcode in workings])
append_puzzle_answer_to_yaml(4,1,"Fewest instructions", final_answer, workings)



workings = {}
workings["totals"] = {
        "total_barcodes" : len(puzzle_input),
        "total_unique_barcodes" : len(set(puzzle_input)),
        "minimum_instructions": 0
}
single_barcode = "".join(puzzle_input).strip()
process_barcode_list([single_barcode])
final_answer = sum([workings[barcode]["minimum_instructions"] for barcode in workings])
append_puzzle_answer_to_yaml(4,2,"Fewest instructions for single barcode", final_answer, workings)