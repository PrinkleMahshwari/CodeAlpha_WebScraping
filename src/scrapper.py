# 1. Import the libraries
import requests
from bs4 import BeautifulSoup
import pandas as pd

# 2. Define the target website and fetch it
url = "http://books.toscrape.com/"
response = requests.get(url)

# 3. Check if successful
if response.status_code == 200:
    print("Successfully connected to the website!\n")
    
    # 4. Parse the HTML
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # 5. Find all the book containers
    books = soup.find_all('article', class_='product_pod')
    
    # Create empty Python lists to store our data
    titles = []
    prices = []
    availabilities = []
    ratings = []
    
    # 6. Loop through each book and extract data
    for book in books:
        
        # Extract Title
        title = book.h3.a['title']
        titles.append(title)
        
        # Extract Price (The fix: finding the p tag and getting its text)
        price = book.find('p', class_='price_color').text
        prices.append(price)
        
        # Extract Availability (We use .strip() to remove extra empty spaces around the text)
        availability = book.find('p', class_='instock availability').text.strip()
        availabilities.append(availability)
        
        # Extract Rating (Ratings are hidden in the class name, e.g., <p class="star-rating Three">)
        # We grab the list of classes, and take the second one (index 1) which is the word "One", "Two", etc.
        rating = book.find('p', class_='star-rating')['class'][1]
        ratings.append(rating)
        
        # 7. Create a Pandas DataFrame
    df = pd.DataFrame({
        'Title': titles,
        'Price': prices,
        'Availability': availabilities,
        'Rating': ratings
    })
    
    # DATA CLEANING: Fix the encoding issue with the Pound symbol
    df['Price'] = df['Price'].str.replace('Â', '')
    
    # Show the data as a neat table in the terminal (using tabulate)
    print("Preview of the scraped data:")
    print(df.to_markdown(index=False)) # This creates a beautiful grid!
    
    # 8. Export the DataFrame to a CSV file (Industry standard)
    df.to_csv('data/books_data.csv', index=False)
    
    # 9. Export the DataFrame to an EXCEL file (Neat rows and columns format)
    df.to_excel('data/books_data.xlsx', index=False)
    
    print("\n✅ Data successfully saved to 'data/books_data.csv' and 'data/books_data.xlsx'!")

else:
    print(f"Failed to retrieve the webpage. Status code: {response.status_code}")


