import aiosqlite
from datetime import date, timedelta

DB_NAME = "bot.db"


async def init_db():
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            streak INTEGER DEFAULT 0,
            best_streak INTEGER DEFAULT 0
        )
        """)
        await db.execute("""
        CREATE TABLE IF NOT EXISTS workouts (
            user_id INTEGER,
            workout_date TEXT,
            status TEXT
        )
        """)
        await db.commit()


async def add_user(user_id: int):
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute(
            "INSERT OR IGNORE INTO users (user_id) VALUES (?)",
            (user_id,)
        )
        await db.commit()


async def mark_workout(user_id: int, status: str):
    today = date.today().isoformat()

    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute(
            "INSERT INTO workouts (user_id, workout_date, status) VALUES (?, ?, ?)",
            (user_id, today, status)
        )

        if status == "done":
            await db.execute("""
                UPDATE users
                SET streak = streak + 1,
                    best_streak = MAX(best_streak, streak + 1)
                WHERE user_id = ?
            """, (user_id,))
        else:
            await db.execute("""
                UPDATE users
                SET streak = 0
                WHERE user_id = ?
            """, (user_id,))

        await db.commit()

async def get_week_stats(user_id: int):
    today = date.today()
    week_ago = today - timedelta(days=7)
    async with aiosqlite.connect(DB_NAME) as db:
            async with db.execute(
                """
                SELECT COUNT(*) FROM workouts
                WHERE user_id = ? 
                AND status = 'done' 
                AND workout_date BETWEEN ? AND ?
                """,
                (user_id, week_ago.isoformat(), today.isoformat())
            ) as cursor:
                result = await cursor.fetchone()
                return result[0] if result else 0
        
async def get_stats(user_id: int):
    async with aiosqlite.connect(DB_NAME) as db:
        async with db.execute(
            "SELECT streak, best_streak FROM users WHERE user_id = ?",
            (user_id,)
        ) as cursor:
            return await cursor.fetchone()