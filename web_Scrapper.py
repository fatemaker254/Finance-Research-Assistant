from selenium import webdriver
from selenium.webdriver.common.by import By
import pandas as pd
import time

# Setup browser driver
driver = webdriver.Chrome()

url = "https://books.toscrape.com/"
driver.get(url)
time.sleep(2)

book_titles = []
book_prices = []
book_availability = []
book_ratings = []

# Scrape data
books = driver.find_elements(By.CLASS_NAME, "product_pod")

for book in books:
    title = book.find_element(By.TAG_NAME, "h3").text
    price = book.find_element(By.CLASS_NAME, "price_color").text
    availability = book.find_element(By.CLASS_NAME, "instock").text.strip()
    rating = book.find_element(By.CSS_SELECTOR, "p.star-rating").get_attribute("class").split()[-1]

    book_titles.append(title)
    book_prices.append(price)
    book_availability.append(availability)
    book_ratings.append(rating)

# Save Data to CSV
data = {
    "Title": book_titles,
    "Price": book_prices,
    "Availability": book_availability,
    "Rating": book_ratings
}

df = pd.DataFrame(data)
df.to_csv("books_data.csv", index=False)

print("Data scraped and saved as books_data.csv")

driver.quit()
