from bs4 import BeautifulSoup
import requests
import pandas as pd
import matplotlib.pyplot as plt

menu = """
  -----------------------------------
  |       WEB TRAFFIC ANALYSER      |
  |           by william            |
  -----------------------------

  [1] Scrape most visited websites
  [2] Visualize Data
  [3] Exit
"""

while True:
    print(menu)
    choice = input("Enter your choice: ")


    if choice == "1":
        url = "https://en.wikipedia.org/wiki/List_of_most-visited_websites"
        headers = {
            "User-Agent": "WebTrafficAnalyser/1.0"
        }

        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        doc = BeautifulSoup(response.text, "html.parser")

        tbody = doc.tbody
        trs = tbody.find_all("tr")

        websites = {}

        for tr in trs:
            if not tr.find("td"):
                continue

            cells = tr.find_all(["th", "td"])

            if len(cells) > 6:
                domain = cells[1].text.strip()
                site_type = cells[4].text.strip()
                rank = cells[2].text.split("(")[0].strip()
                country = cells[6].text.strip()

                websites[domain] = {"rank": rank, "country": country, "type": site_type}
                

        df = pd.DataFrame.from_dict(websites, orient="index").reset_index()
        df.columns = ["domain", "rank", "country", "type"]
        df.to_csv("most_visited_websites.csv", index=False)

        print("[!] Data scraped and saved to CSV")
        print(f"[!] First 5 rows of the DataFrame:")
        print("                            ")
        
        print(df.head(5))

    elif choice == "2":

        print(" Chart types: ")
        print(" [1] Bar Chart (comparison of ranks by domain)")
        print(" [2] Pie Chart (distribution of websites by country)")
        chart_choice = input("Enter your choice: ")


        if chart_choice == "1":
            try:
                df = pd.read_csv("most_visited_websites.csv")
            except FileNotFoundError:
                print("[!]CSV file not found")
                print("[!] Please scrape the data first by selecting option 1")
                continue

            plt.figure(figsize=(12, 5))
            plt.bar(df["domain"], df["rank"].astype(int), width=0.8)
            plt.xlabel("Domain")
            plt.ylabel("Rank")
            plt.title("Most Visited Websites")
            plt.xticks(rotation=90)
            plt.tight_layout()
            plt.show()
                



        elif choice == "2":
            try:
                df = pd.read_csv("most_visited_websites.csv")
            except FileNotFoundError:
                print("[!]CSV file not found")
                print("[!] Please scrape the data first by selecting option 1")
                continue

            
            country_counts = df["country"].value_counts() 

            plt.figure(figsize=(10, 7))
            plt.pie(country_counts, labels=country_counts.index, autopct="%1.1f%%", startangle=140, pctdistance=0.85)
            plt.axis("equal")
            plt.tight_layout()
            plt.show()





        else:
             print("[!] Invalid chart choice:[1-2]")
             input("[!] Press Enter to continue...")

         




    elif choice == "3":

        print("[!]Exiting...")
        break

    else:
        print("[!] Invalid input:[1-3]")



