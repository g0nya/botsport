from apscheduler.schedulers.asyncio import AsyncIOScheduler
from aiogram import Bot
from keyboards import workout_keyboard


scheduler = AsyncIOScheduler()


def start_scheduler(bot: Bot, user_id: int):
    job_id = f"workout_{user_id}"

    if scheduler.get_job(job_id):
        return

    scheduler.add_job(
        send_reminder,
        trigger="interval",
        days=2,
        id=job_id,
        args=[bot, user_id]
    )

    if not scheduler.running:
        scheduler.start()


async def send_reminder(bot: Bot, user_id: int):
    await bot.send_message(
        user_id,
        "Сегодня тренировка 💪",
        reply_markup=workout_keyboard(),
    )