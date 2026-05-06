from aiogram.types import InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from engine.getdata import get_regions

region_callbacks = [r["callback_data"] for r in get_regions()]
region_api_names = {r["callback_data"]: r["api_name"] for r in get_regions()}

# Regions button
# ----------------------------------------------------------------------------------------------------------------------
def regions_button():
    regions = get_regions()
    ikb = InlineKeyboardBuilder()
    for region in regions:
        ikb.add(InlineKeyboardButton(text=region["name"], callback_data=region["callback_data"]))
    ikb.adjust(2)
    return ikb.as_markup()

# Weather types button
# ----------------------------------------------------------------------------------------------------------------------
def weather_types_button(city: str):
    ikb = InlineKeyboardBuilder()
    ikb.add(InlineKeyboardButton(text="🌤 Bugun", callback_data=f"today__{city}"))
    ikb.add(InlineKeyboardButton(text="📅 7 kunlik", callback_data=f"weekly__{city}"))
    ikb.adjust(2)
    return ikb.as_markup()