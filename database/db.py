async def create_tables(pool):
    async with pool.acquire() as conn:
        await conn.execute("""
            create table if not exists users(
                telegram_id bigint primary key,
                name varchar(50) not null,
                city varchar(50) not null
            );

            create table if not exists zones(
                id serial primary key,
                title varchar(50) not null unique
            );

            create table if not exists desks(
                id serial primary key,
                zone_id integer not null references zones(id),
                title varchar(50) not null,
                price integer not null check(price>0)
            );

            create table if not exists visits(
                id serial primary key,
                user_id bigint not null references users(telegram_id),
                desk_id integer not null references desks(id),
                hours integer not null check(hours between 1 and 12),
                status varchar(10) not null default 'new'
                    check(status in ('new','done','canceled'))
            );

            create table if not exists ratings(
                user_id bigint not null references users(telegram_id),
                desk_id integer not null references desks(id),
                stars integer not null check(stars between 1 and 5),
                primary key(user_id,desk_id)
            );
        """)
