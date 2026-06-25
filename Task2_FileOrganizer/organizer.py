import os
import shutil
import json
import logging
import argparse


# ----------------------------
# Logging Setup
# ----------------------------

logging.basicConfig(
    filename="organizer.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)


# ----------------------------
# Load Config File
# ----------------------------

with open("config.json", "r") as file:
    FILE_TYPES = json.load(file)


# ----------------------------
# Get Category
# ----------------------------

def get_category(extension):

    for category, extensions in FILE_TYPES.items():

        if extension.lower() in extensions:
            return category

    return "Others"


# ----------------------------
# Organize Files
# ----------------------------

def organize_files(folder_path):

    if not os.path.exists(folder_path):

        raise FileNotFoundError(
            f"Folder '{folder_path}' does not exist"
        )

    for filename in os.listdir(folder_path):

        full_path = os.path.join(
            folder_path,
            filename
        )

        if os.path.isdir(full_path):
            continue

        extension = os.path.splitext(
            filename
        )[1]

        category = get_category(extension)

        destination_folder = os.path.join(
            folder_path,
            category
        )

        os.makedirs(
            destination_folder,
            exist_ok=True
        )

        destination = os.path.join(
            destination_folder,
            filename
        )

        shutil.move(
            full_path,
            destination
        )

        message = (
            f"Moved {filename} "
            f"to {category}"
        )

        print(message)

        logging.info(message)


# ----------------------------
# Main Function
# ----------------------------

def main():

    parser = argparse.ArgumentParser(
        description="File Organizer"
    )

    parser.add_argument(
        "folder",
        help="Folder to organize"
    )

    args = parser.parse_args()

    try:

        organize_files(args.folder)

        print(
            "\nOrganization completed successfully!"
        )

        logging.info(
            "Organization completed"
        )

    except Exception as error:

        print(
            f"\nError: {error}"
        )

        logging.error(str(error))


if __name__ == "__main__":
    main()