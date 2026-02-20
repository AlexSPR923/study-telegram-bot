import aiosqlite

async def add_user(user_id, username, first_name, second_name, city):
    async with aiosqlite.connect('tgdb.db') as db:
        await db.execute('CREATE TABLE IF NOT EXISTS users(user_id BIGINT, username TEXT, first_name TEXT, second_name TEXT, city TEXT)')
        await db.execute('INSERT INTO users(user_id, username, first_name, second_name, city) VALUES (?, ?, ?, ?, ?)', 
                         (user_id, username, first_name, second_name, city))
        await db.commit()

