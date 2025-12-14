from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

def workout_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🏋️ Пошёл", callback_data="workout_done"),
            InlineKeyboardButton(text="😴 Пропустил", callback_data="workout_skip"),
            InlineKeyboardButton(text="📊 Статистика", callback_data="week_stats")

        ]
    ])


# def statistics_workout():
#     [
#         InlineKeyboardButton(text="Статистика за неделю", callback_data="stat_week"),
#         InlineKeyboardButton(text="Статистика за месяц", callback_data="stat_mouth"),

#     ]