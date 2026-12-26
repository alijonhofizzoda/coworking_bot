async def top_three(pool):
    async with pool.acquire() as conn:
        return await conn.fetch("""
            select desks.title,sum(visits.hours) as total_hours
            from desks
            join visits on visits.desk_id=desks.id
            where visits.status!='canceled'
            group by desks.id,desks.title
            order by total_hours desc,desks.title
            limit 3
        """)

async def no_visits(pool):
    async with pool.acquire() as conn:
        return await conn.fetch("""
            select desks.title,zones.title as zone_title
            from desks
            join zones on zones.id=desks.zone_id
            where not exists(
                select 1 from visits
                where visits.desk_id=desks.id and visits.status!='canceled'
            )
            order by desks.title
        """)

async def expensive(pool):
    async with pool.acquire() as conn:
        return await conn.fetch("""
            select desks.title,desks.price,zones.title as zone_title
            from desks
            join zones on zones.id=desks.zone_id
            where desks.price>(
                select avg(other_desks.price)
                from desks as other_desks
                where other_desks.zone_id=desks.zone_id
            )
            order by desks.price desc,desks.title
        """)

async def best_clients(pool):
    async with pool.acquire() as conn:
        return await conn.fetch("""
            select users.name,sum(visits.hours*desks.price) as spent
            from users
            join visits on visits.user_id=users.telegram_id
            join desks on desks.id=visits.desk_id
            where visits.status!='canceled'
            group by users.telegram_id,users.name
            having sum(visits.hours*desks.price)>(
                select avg(client_totals.spent)
                from (
                    select visits.user_id,sum(visits.hours*desks.price) as spent
                    from visits
                    join desks on desks.id=visits.desk_id
                    where visits.status!='canceled'
                    group by visits.user_id
                ) as client_totals
            )
            order by spent desc,users.name
        """)
