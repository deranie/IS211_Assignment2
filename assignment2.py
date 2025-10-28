

import urllib.request
import logging
import datetime
import argparse
import sys


def downloadData(url):
    """Download the contents of the URL and return as a string."""
    with urllib.request.urlopen(url) as response:
        data = response.read().decode('utf-8')
    return data


def processData(contents):
    """
    Process CSV data line by line.
    Return a dictionary mapping ID -> (Name, Birthday).
    Log errors for invalid date lines.
    """
    persons = {}
    logger = logging.getLogger("assignment2")

    lines = contents.strip().split('\n')[1:]  # skip header line if any

    for linenum, line in enumerate(lines, start=2):  # line numbers start at 2 if header on line 1
        try:
            id_str, name, birthday_str = line.strip().split(',')
            id_num = int(id_str)
            birthday = datetime.datetime.strptime(birthday_str, "%d/%m/%Y")
            persons[id_num] = (name, birthday)
        except ValueError:
            # invalid date or format
            id_str = line.split(',')[0] if ',' in line else 'Unknown'
            logger.error(f"Error processing line #{linenum} for ID #{id_str}")

    return persons


def displayPerson(id, personData):
    """Display person details or indicate if not found."""
    if id in personData:
        name, birthday = personData[id]
        print(f"Person #{id} is {name} with a birthday of {birthday.date()}")
    else:
        print("No user found with that id")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", required=True, help="URL to the data file")
    args = parser.parse_args()

    # configure logger
    logging.basicConfig(filename='errors.log', level=logging.ERROR)

    try:
        csvData = downloadData(args.url)
    except Exception as e:
        print(f"Error downloading data: {e}")
        sys.exit(1)

    personData = processData(csvData)

    # user input loop
    while True:
        try:
            user_input = int(input("Enter an ID number (<=0 to quit): "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if user_input <= 0:
            print("Exiting program.")
            break

        displayPerson(user_input, personData)


if __name__ == "__main__":
    main()
