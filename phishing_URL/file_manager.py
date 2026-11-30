import csv


FILE_NAME = "scan_history.csv"


def create_csv_file():
    """
    Creates the CSV file with column headings if it does not
    already exist.

    File handling is separated into its own module so that
    main.py does not contain all the file-processing logic.
    """

    try:
        with open(FILE_NAME, "x", newline="") as file:
            writer = csv.writer(file)

            writer.writerow([
                "Scan ID",
                "URL",
                "Risk Score",
                "Classification"
            ])

    except FileExistsError:
        # The file already exists, so there is nothing to create.
        pass


def save_scan(scan_id, url, score, classification):
    """
    Saves one URL analysis result into the CSV file.

    CSV files are useful for maintaining a simple history
    of all URLs analyzed by the program.
    """

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            scan_id,
            url,
            score,
            classification
        ])


def read_scans():
    """
    Reads all previously stored scan records from the CSV file.
    """

    create_csv_file()

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)

        # Convert the CSV reader into a list so that the
        # calling program can easily process the records.
        records = list(reader)

    return records