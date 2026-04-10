#The Concept: Grab the current price of Bitcoin or the headline of a news site.
import requests
from bs4 import BeautifulSoup
def get_bitcoin_price():
    url = "https://www.coindesk.com/price/bitcoin"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    price = soup.find('div', class_='price-large').text
    return price            
bitcoin_price = get_bitcoin_price()
print(f"The current price of Bitcoin is: {bitcoin_price}")  

response = requests.get("https://www.bbc.com/news")
soup = BeautifulSoup(response.text, 'html.parser')
headlines = soup.find_all('h3')
print("BBC News Headlines:")    
for headline in headlines[:10]:  # Print the top 10 headlines
    print(headline.text.strip())
