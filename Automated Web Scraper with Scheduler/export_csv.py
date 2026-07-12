import sqlite3
import csv


def export_to_csv():
    connection = sqlite3.connect("scraper.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM quotes")

    quotes = cursor.fetchall()

    with open("quotes.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow(["ID", "Quote", "Author"])
        writer.writerows(quotes)

    connection.close()

    print("Data exported to CSV!")


export_to_csv()