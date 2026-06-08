# Import necessary libraries
import requests
from bs4 import BeautifulSoup

# Define a function to scrape the web for the top 3 Python web frameworks
def get_top_python_frameworks(year):
    url = f'https://example.com/python-web-frameworks-{year}'
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    frameworks = soup.find_all('h2', class_='framework-name')[:3]
    return [f.text.strip() for f in frameworks]

# Call the function and print the results
if __name__ == '__main__':
    year = 2025
    top_frameworks = get_top_python_frameworks(year)
    print(f'Top 3 Python web frameworks in {year}: {top_frameworks}')