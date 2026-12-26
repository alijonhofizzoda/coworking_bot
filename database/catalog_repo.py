async def get_zones(pool):
    async with pool.acquire() as conn:
        return await conn.fetch("""
            select zones.id,zones.title,count(desks.id) as desk_count
            from zones
            left join desks on desks.zone_id=zones.id
            group by zones.id,zones.title
            order by zones.title
        """)

async def get_desks(pool,zone_id):
    async with pool.acquire() as conn:
        return await conn.fetch(
            "select id,title,price from desks where zone_id=$1 order by title",
            zone_id
        )

async def get_desk(pool,desk_id):
    async with pool.acquire() as conn:
        return await conn.fetchrow("""
            select desks.id,desks.title,desks.price,zones.title as zone_title,
                   avg(ratings.stars) as average_rating,count(ratings.stars) as rating_count
            from desks
            join zones on zones.id=desks.zone_id
            left join ratings on ratings.desk_id=desks.id
            where desks.id=$1
            group by desks.id,desks.title,desks.price,zones.title
        """,desk_id)
