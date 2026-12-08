import requests
import json

BASE = "https://sdp-prem-prod.premier-league-prod.pulselive.com"
HEADERS = {"origin": "https://www.premierleague.com",
           "referer": "https://www.premierleague.com/"}


def get_req(path, **params):
    r = requests.get(BASE + path , headers=HEADERS, params=params, timeout=15)
    r.raise_for_status()
    return r.json()

#data = get_req("/api/v5/competitions/8/seasons/2026/standings")
#print(json.dumps(data, indent=4))


#print(json.dumps(data['tables'][0]['entries'][0]['home'], indent=4))

"""for entry in data['tables'][0]['entries']: #to print in terminal
    print(entry['team'], entry['overall'])"""
#link = https://sdp-prem-prod.premier-league-prod.pulselive.com/api/v5/competitions/8/seasons/2025/standings
#season_2026 = get_req("/api/v5/competitions/8/seasons/2026/standings")
#season_2025 = get_req("/api/v5/competitions/8/seasons/2026/standings")
#season_2024 = get_req("/api/v5/competitions/8/seasons/2024/standings")
season_2023 = get_req("/api/v5/competitions/8/seasons/2023/standings")


with open('2023.json', 'w', encoding='utf-8') as file:
    json.dump(season_2023, file, indent=4)
