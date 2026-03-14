"""pull world bank indicators for AT and EG."""
import requests
import pandas as pd

COUNTRIES = ["AT", "EG"]

INDICATORS = {
    "NY.GDP.PCAP.CD": "GDP per capita (USD)",
    "SP.POP.TOTL": "Population",
    "SE.SEC.ENRR": "Secondary school enrolment (%)",
}


def fetch(country, indicator):
    url = f"https://api.worldbank.org/v2/country/{country}/indicator/{indicator}?format=json&per_page=100"
    r = requests.get(url, timeout=30)
    j = r.json()
    rows = j[1] or []
    df = pd.DataFrame(rows)
    if df.empty:
        return df
    df = df[["date", "value"]].rename(columns={"date": "year"})
    df["year"] = df["year"].astype(int)
    df["country"] = country
    df["indicator"] = indicator
    return df.sort_values("year")


def fetch_all():
    frames = []
    for c in COUNTRIES:
        for ind in INDICATORS:
            frames.append(fetch(c, ind))
    return pd.concat(frames, ignore_index=True)


if __name__ == "__main__":
    df = fetch_all()
    print(df.head())
