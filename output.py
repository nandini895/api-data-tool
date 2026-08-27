import json
import csv


def save_json(data, filename):
    with open(filename, "w") as file:
        json.dump(data, file, indent=4)


def save_csv(data, filename):
    with open(filename, "w", newline="") as file:

        fieldnames = data[0].keys()

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(data)