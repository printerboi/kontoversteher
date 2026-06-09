import csv
import json
import time

from Kontoversteher.CSVParser import CSVParser
from Kontoversteher.Classifier import Classierfier

maximum_entries_to_classify = 50
output_file_path = "classified_transactions.csv"

csv_parser = CSVParser()
entries = csv_parser.parse("test.csv")

classifier = Classierfier()

field_names = list(entries[0].keys()) + [
    "category",
    "classification_confidence",
    "classification_reason",
]

with open(output_file_path, "w", newline="", encoding="utf-8") as output_file:
    csv_writer = csv.DictWriter(output_file, fieldnames=field_names)
    csv_writer.writeheader()

    for entry_index, transaction in enumerate(entries):
        if entry_index >= maximum_entries_to_classify:
            break

        iteration_start_time = time.perf_counter()

        classification_response = classifier.classify(
            transaction["Auftraggeber/Empf�nger"],
            transaction["Verwendungszweck"],
        )

        if isinstance(classification_response, str):
            classification_result = json.loads(classification_response)
        else:
            classification_result = classification_response

        output_row = transaction.copy()
        output_row["category"] = classification_result["category"]
        output_row["classification_confidence"] = classification_result["confidence"]
        output_row["classification_reason"] = classification_result["reason"]

        csv_writer.writerow(output_row)
        output_file.flush()

        iteration_duration_seconds = (
            time.perf_counter() - iteration_start_time
        )

        print(
            f"[{entry_index + 1}/{maximum_entries_to_classify}] "
            f"{classification_result['category']} "
            f"({iteration_duration_seconds:.2f}s)"
        )