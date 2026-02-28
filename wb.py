"""pull world bank indicator for AT and EG. just trying the api."""
import requests
import pandas as pd


def fetch(country, indicator):
    url = f"https://api.worldbank.org/v2/country/{country}/indicator/{indicator}?format=json&per_page=100"
    r = requests.get(url, timeout=30)
    j = r.json()
    rows = j[1]
    df = pd.DataFrame(rows)
    df = df[["date", "value"]]
    df["country"] = country
    return df


if __name__ == "__main__":
    df = fetch("AT", "NY.GDP.PCAP.CD")
    print(df.head())
