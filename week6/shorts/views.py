import csv
import numpy as np
from PIL import Image


def main():
    # Can open multiple file at once, using "with"
    with open("views.csv", "r") as views, open("analysis.csv", "w") as analysis:
        # Not using fieldnames because 1st row is alr have the headers
        reader = csv.DictReader(views)

        # Introducing csv.DictWriter
        # Case 1
        writer = csv.DictWriter(analysis, fieldnames=["id", "english_title", "japanese_title", "brightness"])
        # Case 2 (copying from reader fieldname)
        writer = csv.DictWriter(analysis, fieldnames=reader.fieldnames + ["brightness"])

        # .writeheader(write the header according to previous defined fieldname)
        writer.writeheader()

        for row in reader:
            brightness = calculate_brightness(f"{row['id']}.jpeg")
            print(row["id"])
            print(round(brightness, 2))

            # Writing content into analysis.csv
            # Case 1 (adding key and values)
            row["brightness"] = round(brightness, 2)
            writer.writerow(row)
            # Case 2 (manual type-in)
            writer.writerow(
                {
                    "id": row["id"],
                    "english_title": row["english_title"],
                    "japanese_title": row["japanese_title"],
                    "brightness": round(brightness, 2)
                }
            )


def calculate_brightness(filename):
    with Image.open(filename) as image:
        brightness = np.mean(np.array(image.convert("L"))) / 255
    return brightness


if __name__ == "__main__":
    main()