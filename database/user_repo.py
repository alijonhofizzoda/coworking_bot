async def get_user(pool,telegram_id):
    async with pool.acquire() as conn:
        return await conn.fetchrow(
            "select * from users where telegram_id=$1",
            telegram_id
        )

async def add_user(pool,telegram_id,name,city):
    async with pool.acquire() as conn:
        await conn.execute(
            "insert into users(telegram_id,name,city) values($1,$2,$3) on conflict(telegram_id) do update set name=$2,city=$3",
            telegram_id,name,city
        )
