import json

def get_regions():
    with open("/home/sarvar/Desktop/Aiogram/Weatherbot/database/regions.json", encoding="utf-8") as file:
        regions = json.load(file)
    return regions