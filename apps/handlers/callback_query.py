from aiogram import Router, F
from aiogram.types import CallbackQuery
from apps.buttons.inline import weather_types_button, region_callbacks, region_api_names
from engine.weather import today_weather, weekly_weather


callback_router = Router()


# Region handler
# ----------------------------------------------------------------------------------------------------------------------
@callback_router.callback_query(F.data.in_(region_callbacks))
async def region_handler(callback: CallbackQuery):
    city = region_api_names[callback.data]
    await callback.message.answer("Qaysi ma'lumot kerak?", reply_markup=weather_types_button(city))
    await callback.answer()


# Today weather
# ----------------------------------------------------------------------------------------------------------------------
@callback_router.callback_query(F.data.startswith("today__"))
async def today_handler(callback: CallbackQuery):
    city = callback.data.split("__")[1]
    result = today_weather(city)
    await callback.message.answer(result)
    await callback.answer()


# Weekly weather
# ----------------------------------------------------------------------------------------------------------------------
@callback_router.callback_query(F.data.startswith("weekly__"))
async def weekly_handler(callback: CallbackQuery):
    city = callback.data.split("__")[1]
    result = weekly_weather(city)
    await callback.message.answer(result)
    await callback.answer()