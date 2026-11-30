from file_manager import read_scans


def view_history():
    """
    Displays all previously analyzed URLs stored in the CSV file.

    CSV records are converted into dictionaries so that each
    value can be accessed using meaningful keys instead of
    numeric indexes.
    """

    records = read_scans()

    # The first row contains the CSV column headings.
    if len(records) <= 1:
        print("\nNo scan history available.")
        return

    print("\n================ SCAN HISTORY ================")

    for row in records[1:]:
        # Dictionary: stores information using key-value pairs.
        scan = {
            "id": row[0],
            "url": row[1],
            "score": row[2],
            "classification": row[3]
        }

        print("\nScan ID       :", scan["id"])
        print("URL           :", scan["url"])
        print("Risk Score    :", scan["score"])
        print("Classification :", scan["classification"])

    print("\n===============================================")


def search_scan():
    """
    Searches the scan history using a keyword.

    The keyword can be part of the URL or classification.
    """

    keyword = input("\nEnter search keyword: ").strip().lower()

    records = read_scans()

    found = False

    for row in records[1:]:

        # Dictionary is used to represent one scan record.
        scan = {
            "id": row[0],
            "url": row[1],
            "score": row[2],
            "classification": row[3]
        }

        if (keyword in scan["url"].lower()
                or keyword in scan["classification"].lower()):

            print("\nScan ID       :", scan["id"])
            print("URL           :", scan["url"])
            print("Risk Score    :", scan["score"])
            print("Classification :", scan["classification"])

            found = True

    if not found:
        print("\nNo matching scan found.")


def generate_report():
    """
    Generates a summary of all scanned URLs.

    Lambda is used to sort scan records according to their
    risk score.
    """

    records = read_scans()

    if len(records) <= 1:
        print("\nNo scan data available.")
        return

    scans = []

    for row in records[1:]:

        # Dictionary represents each scan.
        scan = {
            "id": row[0],
            "url": row[1],
            "score": int(row[2]),
            "classification": row[3]
        }

        scans.append(scan)

    # Lambda function sorts the dictionaries by risk score.
    scans.sort(
        key=lambda scan: scan["score"],
        reverse=True
    )

    safe = 0
    suspicious = 0
    high_risk = 0

    for scan in scans:

        if scan["classification"] == "SAFE":
            safe += 1

        elif scan["classification"] == "SUSPICIOUS":
            suspicious += 1

        elif scan["classification"] == "HIGH RISK":
            high_risk += 1

    print("\n==============================================")
    print("             SECURITY REPORT")
    print("==============================================")

    print("Total URLs Scanned :", len(scans))
    print("Safe URLs          :", safe)
    print("Suspicious URLs    :", suspicious)
    print("High Risk URLs     :", high_risk)

    print("\n---------- HIGHEST RISK URLS ----------")

    # Display the top 5 highest-risk URLs.
    for scan in scans[:5]:

        print("\nScan ID       :", scan["id"])
        print("URL           :", scan["url"])
        print("Risk Score    :", scan["score"])
        print("Classification :", scan["classification"])

    print("\n==============================================")