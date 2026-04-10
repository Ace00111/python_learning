import requests
from datetime import datetime

# Coins you want to track
coins = ["bitcoin", "ethereum", "solana"]

# API URL
url = "https://api.coingecko.com/api/v3/simple/price"

params = {
    "ids": ",".join(coins),
    "vs_currencies": "usd"
}

# Fetch data
response = requests.get(url, params=params)
data = response.json()

# Get current time
now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# Save to file
with open("prices.txt", "a") as file:
    file.write(f"\n--- {now} ---\n")
    
    for coin in coins:
        price = data[coin]["usd"]
        file.write(f"{coin.upper()}: ${price}\n")

print("Prices saved successfully!")

import time

while True:
    # (put the previous code here)

    print("Waiting 5 minutes...")
    time.sleep(300)  # 300 seconds = 5 minutes