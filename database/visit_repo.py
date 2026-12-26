async def add_visit(pool,user_id,desk_id,hours):
    async with pool.acquire() as conn:
        return await conn.fetchval("""
            insert into visits(user_id,desk_id,hours)
            values($1,$2,$3)
            returning id
        """,user_id,desk_id,hours)

async def get_visits(pool,user_id):
    async with pool.acquire() as conn:
        return await conn.fetch("""
            select visits.id,visits.hours,visits.status,desks.title,desks.price,
                   visits.hours*desks.price as total
            from visits
            join desks on desks.id=visits.desk_id
            where visits.user_id=$1
            order by visits.id desc
        """,user_id)

async def cancel_visit(pool,visit_id,user_id):
    async with pool.acquire() as conn:
        return await conn.fetchval("""
            update visits
            set status='canceled'
            where id=$1 and user_id=$2 and status='new'
            returning id
        """,visit_id,user_id)

async def save_rating(pool,user_id,desk_id,stars):
    async with pool.acquire() as conn:
        return await conn.fetchval("""
            insert into ratings(user_id,desk_id,stars)
            select $1,$2,$3
            where exists(
                select 1 from visits
                where user_id=$1 and desk_id=$2 and status in ('new','done')
            )
            on conflict(user_id,desk_id)
            do update set stars=$3
            returning stars
        """,user_id,desk_id,stars)
