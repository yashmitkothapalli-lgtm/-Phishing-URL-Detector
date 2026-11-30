import random

from analyzer import URLAnalyzer
from file_manager import create_csv_file, save_scan
from report import view_history, search_scan, generate_report


def analyze_url():
    """
    Gets a URL from the user, performs security analysis,
    generates a random scan ID, and stores the result.
    """

    url = input("\nEnter URL: ").strip()

    if url == "":
        print("URL cannot be empty.")
        return

    # Random number generation is used to create
    # a unique-looking scan ID for the current analysis.
    scan_id = random.randint(1000, 9999)

    analyzer = URLAnalyzer(url)

    result = analyzer.analyze()

    analyzed_url = result[0]
    score = result[1]
    classification = result[2]
    reasons = result[3]

    print("\n========== URL ANALYSIS ==========")

    print("Scan ID:", scan_id)
    print("URL:", analyzed_url)
    print("Risk Score:", score, "/ 100")
    print("Classification:", classification)

    print("\nReasons:")

    if reasons:

        for reason in reasons:
            print("-", reason)

    else:
        print("- No suspicious indicators detected")

    print("==================================")

    save_scan(
        scan_id,
        analyzed_url,
        score,
        classification
    )

    print("Scan result saved successfully.")


def main():
    """
    Main menu of the Phishing URL Detection System.

    A while loop keeps the application running until the
    user selects the Exit option.
    """

    create_csv_file()

    while True:

        print("\n")
        print("==============================================")
        print("       PHISHING URL DETECTION SYSTEM")
        print("==============================================")
        print("1. Analyze URL")
        print("2. View Scan History")
        print("3. Search Scan")
        print("4. Generate Security Report")
        print("5. Exit")
        print("==============================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":

            analyze_url()

        elif choice == "2":

            view_history()

        elif choice == "3":

            search_scan()

        elif choice == "4":

            generate_report()

        elif choice == "5":

            print("\nThank you for using the Phishing URL Detector.")
            break

        else:

            print("\nInvalid choice. Please enter 1-5.")


# Program execution starts here.
main()