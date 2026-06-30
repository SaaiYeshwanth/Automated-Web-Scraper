from scraper import scrape_website
from database import create_db, save_data, get_data
from datetime import datetime

create_db()


while True:

    print("\n===== WEB SCRAPER =====")
    print("1. Scrape Website")
    print("2. View Stored Data")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        urls = input("Enter website URLs (comma separated): ").strip()
        url_list = urls.split(",")

        success_count = 0
        fail_count = 0

        print("\n===== STARTING BATCH SCRAPE =====")

        for url in url_list:

            url = url.strip()

            if not url.startswith(("http://", "https://")):
                url = "https://" + url

            result = scrape_website(url)

            if "error" in result:
                print(f"\nFailed: {url}")
                print("Reason:", result["error"])
                fail_count += 1
                continue

            time_now = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

            save_data(result["title"], result["url"], time_now)

            print(f"\nSuccess: {result['url']}")
            print("Title:", result["title"])

            success_count += 1

        print("\n===== BATCH SUMMARY =====")
        print("Total URLs :", len(url_list))
        print("Successful :", success_count)
        print("Failed :", fail_count)


    elif choice == "2":

        rows = get_data()

        print("\n===== STORED DATA =====")

        for row in rows:
            print("----------------------")
            print("ID:", row[0])
            print("Title:", row[1])
            print("URL:", row[2])
            print("Time:", row[3])

    elif choice == "3":
        print("Exiting...")
        break

    else:
        print("Invalid choice")
