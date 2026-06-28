import requests
from bs4 import BeautifulSoup
import csv

url = "https://quotes.toscrape.com/"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

quotes = soup.find_all("div", class_="quote")

file_path = r"C:\Users\ronak\OneDrive\Documents\quotes_dataset_new.csv"

with open(file_path, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Quote", "Author", "Tags"])

    for quote in quotes:
        text = quote.find("span", class_="text").text.strip()
        author = quote.find("small", class_="author").text.strip()
        tags = quote.find_all("a", class_="tag")

        tag_list = []
        for tag in tags:
            tag_list.append(tag.text.strip())

        writer.writerow([text, author, ", ".join(tag_list)])

print("Dataset saved as quotes_dataset_new.csv")
