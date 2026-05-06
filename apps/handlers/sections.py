from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message
from apps.buttons.inline import regions_button
from apps.buttons.reply import main_menu

section_router = Router()

# Start handler
# ----------------------------------------------------------------------------------------------------------------------
@section_router.message(CommandStart())
async def start_handler(message: Message) -> None:
    await message.answer(
        f"👋 Salom, <b>{message.from_user.first_name}</b>!\n\n"
        "🌤 <b>Ob-havo botiga xush kelibsiz!</b>\n\n"
        "📍 Quyidagilardan birini tanlang:",
        parse_mode="HTML", reply_markup=main_menu()
    )


# Regions
# ----------------------------------------------------------------------------------------------------------------------
@section_router.message(F.text == "🌎 Ob-havoni bilish")
async def region_handler(message: Message) -> None:
    await message.answer("Viloyat yoki shaharni tanlang!", reply_markup=regions_button())


# About us
# ----------------------------------------------------------------------------------------------------------------------
@section_router.message(F.text == "ℹ️ Bot haqida")
async def about_us_handler(message: Message) -> None:
    await message.answer(
        "🤖 <b>Bot haqida</b>\n\n"
        "📌 <b>Nomi:</b> Weather bot\n"
        "👨‍💻 <b>Dasturchi:</b> Sarvar\n"
        "🛠 <b>Texnologiyalar:</b> Python, Aiogram, OpenWeatherMap API\n\n"
        "🌍 <b>Imkoniyatlari:</b>\n"
        "• O'zbekistonning barcha viloyatlari ob-havosi\n"
        "• Harorat, namlik, shamol tezligi\n"
        "• Real vaqt ma'lumotlari\n\n"
        "📬 <b>Murojaat uchun:</b> @sarvar_vx\n\n"
        "⚡️ <i>Powered by CLX Studio</i>",
        parse_mode="HTML"
    )