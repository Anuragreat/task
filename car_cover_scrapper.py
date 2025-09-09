from selenium import webdriver
from bs4 import BeautifulSoup
import time
import csv

url = "https://www.olx.in/items/q-car-cover"


driver = webdriver.Chrome()
driver.get(url)

time.sleep(5)  

soup = BeautifulSoup(driver.page_source, "html.parser")
driver.quit()

# Save to CSV
with open(r"C:\Users\Anurag Yadav\Downloads\olx_car.csv", "w", newline="", encoding="utf-8") as file:
#change with your own local directory address 
    writer = csv.writer(file)
    writer.writerow(["Title", "Price", "Location", "Link"])

    for item in soup.select("li[data-aut-id='itemBox3']"):
        title = item.select_one("span[data-aut-id='itemTitle']")
        price = item.select_one("span[data-aut-id='itemPrice']")
        location = item.select_one("span[data-aut-id='item-location']")
        link = item.find("a", href=True)

        writer.writerow([
            title.text.strip() if title else "N/A",
            price.text.strip() if price else "N/A",
            location.text.strip() if location else "N/A",
            "https://www.olx.in" + link["href"] if link else "N/A"
        ])

print("Data saved in olx_car.csv")
#in the data, there are some null values  those are either ads or the service section like in this code there are car service section so tag used for price in those a little different 


