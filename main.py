import asyncio

from aiogram import Bot,Dispatcher

from config import BOT_TOKEN,DATABASE_URL
from database.db import create_tables
from handlers.registration import router as registration_router
from handlers.catalog import router as catalog_router
from handlers.visits import router as visits_router
from handlers.profile import router as profile_router
from handlers.reports import router as reports_router
from handlers.other import router as other_router

async def main():
    import asyncpg

    pool=await asyncpg.create_pool(DATABASE_URL)
    await create_tables(pool)

    bot=Bot(BOT_TOKEN)
    dp=Dispatcher()
    dp["pool"]=pool

    dp.include_router(registration_router)
    dp.include_router(catalog_router)
    dp.include_router(visits_router)
    dp.include_router(profile_router)
    dp.include_router(reports_router)
    dp.include_router(other_router)

    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()
        await pool.close()

if __name__=="__main__":
    asyncio.run(main())
