async def get_profile(pool,user_id):
    async with pool.acquire() as conn:
        return await conn.fetchrow("""
            select users.name,users.city,
                   count(visits.id) as visit_count,
                   coalesce(sum(visits.hours*desks.price),0) as spent
            from users
            left join visits on visits.user_id=users.telegram_id
                and visits.status!='canceled'
            left join desks on desks.id=visits.desk_id
            where users.telegram_id=$1
            group by users.telegram_id,users.name,users.city
        """,user_id)
