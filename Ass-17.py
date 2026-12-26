import requests
from bs4 import BeautifulSoup

# Website URL
url = "https://example.com"

# Send request
response = requests.get(url)

# Parse HTML content
soup = BeautifulSoup(response.text, "html.parser")

# Extract website title
title = soup.title.text
print("Website Title:", title)

# Extract headings
headings = soup.find_all("h1")

for heading in headings:
    print("Heading:", heading.text)

print("Web scraping completed successfully!")