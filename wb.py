"""pull world bank indicators for AT and EG.

api: https://api.worldbank.org/v2/country/{iso}/indicator/{ind}?format=json&per_page=100
"""
import requests
import pandas as pd

COUNTRIES = {"AT": "Austria", "EG": "Egypt"}

INDICATORS = {
    "NY.GDP.PCAP.CD": "GDP per capita (USD)",
    "SP.POP.TOTL": "Population",
    "SE.SEC.ENRR": "Secondary school enrolment (%)",
    # TODO add: SP.DYN.LE00.IN (life expectancy), IT.NET.USER.ZS (internet users %)
}


def fetch(country: str, indicator: str) -> pd.DataFrame:
    url = f"https://api.worldbank.org/v2/country/{country}/indicator/{indicator}"
    r = requests.get(url, params={"format": "json", "per_page": 100}, timeout=30)
    r.raise_for_status()
    j = r.json()
    if not isinstance(j, list) or len(j) < 2:
        return pd.DataFrame()
    rows = j[1] or []
    df = pd.DataFrame(rows)
    if df.empty:
        return df
    df = df[["date", "value"]].rename(columns={"date": "year"})
    df["year"] = df["year"].astype(int)
    df["country"] = country
    df["indicator"] = indicator
    return df.sort_values("year")


def fetch_all() -> pd.DataFrame:
    frames = []
    for c in COUNTRIES:
        for ind in INDICATORS:
            frames.append(fetch(c, ind))
    return pd.concat(frames, ignore_index=True)


if __name__ == "__main__":
    df = fetch_all()
    print(df.head())
    df.to_csv("out_wb.csv", index=False)
    print(f"wrote {len(df)} rows")
