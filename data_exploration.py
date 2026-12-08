import json
import pprint

with open('2023.json', 'r', encoding='utf-8') as file:
    data = json.load(file)
    
pprint.pprint(data)