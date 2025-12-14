import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command
from keyboards import workout_keyboard

from config import BOT_TOKEN
from db import init_db, add_user, mark_workout, get_stats, get_week_stats
from scheduler import start_scheduler

bot = Bot(BOT_TOKEN)
dp = Dispatcher()



# @dp.message(Command("stats"))
# async def stats_command(message: Message):
#     count = await get_week_stats(message.from_user.id)
#     await message.answer(
#         f"📊 Статистика за последние 7 дней:\n"
#         f"Тренировок выполнено: {count} 💪"
#     )

   

@dp.message(Command("start"))
async def start_handler(message: Message):
    await add_user(message.from_user.id)
    start_scheduler(bot, message.from_user.id)

    await message.answer(
        "Привет 👋\n"
        "Я буду напоминать тебе о тренировках через день 💪\n\n"
        "Готов начать?",
        reply_markup=workout_keyboard()
  # <- добавили кнопки

    )


@dp.callback_query(F.data == "week_stats")
async def week_stats(callback: CallbackQuery):
    await get_week_stats(callback.from_user.id)
    result = await get_week_stats(callback.from_user.id)

    await callback.message.answer(
        f"📊 Статистика за последние 7 дней:\n"
        f"Тренировок выполнено: {result} 💪"    )
    await callback.answer()


@dp.callback_query(F.data == "workout_done")
async def workout_done(callback: CallbackQuery):
    await mark_workout(callback.from_user.id, "done")
    streak, best = await get_stats(callback.from_user.id)

    await callback.message.answer(
        f"🔥 Отлично!\n"
        f"Текущая серия: {streak}\n"
        f"Лучшая серия: {best}"
    )
    await callback.answer()


@dp.callback_query(F.data == "workout_skip")
async def workout_skip(callback: CallbackQuery):
    await mark_workout(callback.from_user.id, "skip")

    await callback.message.answer(
        "Ничего страшного 👍\n"
        "Завтра будет новый шанс 💪"
    )
    await callback.answer()

# @dp.callback_query(F.data == "week_stats")
# async def week_stats(callback: CallbackQuery):
#     count = await get_week_stats(callback.from_user.id)
#     await callback.message.answer(f"За последние 7 дней ты сделал {count} тренировок")
#     await callback.answer()




async def main():
    await init_db()
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())