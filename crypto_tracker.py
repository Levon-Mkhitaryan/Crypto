#!/usr/bin/python3

import requests
import time
import os
from prettytable import PrettyTable

URL = "https://api.coingecko.com/api/v3/coins/markets"

def get_data():
    params = {
        "vs_currency": "usd",
        "order": "market_cap_desc",
        "per_page": 50,
        "page": 1,
        "sparkline": False,
        "price_change_percentage": "24h"
    }

    response = requests.get(URL, params=params)
    return response.json()

def format_number(number):
    if number >= 1_000_000_000_000:
        return f"{number / 1_000_000_000_000:.2f}T"

    if number >= 1_000_000_000:
        return f"{number / 1_000_000_000:.2f}B"
    
    if number >= 1_000_000:
        return f"{number / 1_000_000:.2f}M"

    return f"{number:,}"

def filter_data(data, name, min_price, min_market_cap, min_volume, min_change):
    result = []

    for coin in data:
        price = coin.get("current_price") or 0
        market_cap = coin.get("market_cap") or 0
        volume = coin.get("total_volume") or 0
        change = coin.get("price_change_percentage_24h") or 0

        if name and name.lower() not in coin.get("name", "").lower():
            continue

        if min_price is not None and price < min_price:
            continue

        if min_market_cap is not None and market_cap < min_market_cap:
            continue

        if min_volume is not None and volume < min_volume:
            continue

        if min_change is not None and change < min_change:
            continue
        
        result.append(coin)

    return result


def show_data(data):
    table = PrettyTable()

    table.field_names = [
        "Name",
        "Symbol",
        "Price",
        "Market Cap",
        "Volume",
        "24h Change"
    ]

    for coin in data:
        name = coin.get("name", "N/A")
        symbol = coin.get("symbol", "N/A").upper()
        price = coin.get("current_price")
        market_cap = coin.get("market_cap")
        volume = coin.get("total_volume")
        change = coin.get("price_change_percentage_24h")

        table.add_row([
            name,
            symbol,
            f"${price:,.1f}" if price is not None else "N/A",
            format_number(market_cap) if market_cap is not None else "N/A",
            format_number(volume) if volume is not None else "N/A",
            f"{change:.2f}%" if change is not None else "N/A"
        ])

    print(table)

def main():
    print("Crypto Market Tracker\n")

    name = input("Search by name: ")
    
    price_input = input("Price > ")
    market_cap_input = input("Market Cap > ")
    volume_input = input("Volume > ")
    change_input = input("24h Change > ")

    min_price = float(price_input) if price_input else None
    min_market_cap = float(market_cap_input) if market_cap_input else None
    min_volume = float(volume_input) if volume_input else None
    min_change = float(change_input) if change_input else None

    while True:
        os.system("cls" if os.name == "nt" else "clear")

        data = get_data()

        filtered_data = filter_data(
            data,
            name,
            min_price,
            min_market_cap,
            min_volume,
            min_change
        )

        print(len(data))
            
        show_data(filtered_data)

        print("\nUpdating every 30 seconds...")
        time.sleep(30)

if __name__ == "__main__":
    main()

































