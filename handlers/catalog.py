from aiogram import Router,F
from aiogram.types import Message,CallbackQuery

from keyboards import zones_keyboard,desks_keyboard,desk_card_keyboard
from database.catalog_repo import get_zones,get_desks,get_desk
from database.visit_repo import save_rating

router=Router()

@router.message(F.text=="Catalog")
async def catalog(message:Message,pool):
    zones=await get_zones(pool)
    await message.answer("Choose a zone:",reply_markup=zones_keyboard(zones))

@router.callback_query(F.data.startswith("zone:"))
async def choose_zone(callback:CallbackQuery,pool):
    zone_id=int(callback.data.split(":")[1])
    desks=await get_desks(pool,zone_id)
    if not desks:
        await callback.answer("Nothing here yet.",show_alert=False)
    else:
        await callback.message.answer("Choose a desk:",reply_markup=desks_keyboard(desks))
        await callback.answer()

@router.callback_query(F.data.startswith("desk:"))
async def choose_desk(callback:CallbackQuery,pool):
    desk_id=int(callback.data.split(":")[1])
    desk=await get_desk(pool,desk_id)
    if not desk:
        await callback.answer("This desk does not exist.")
        return
    if desk["average_rating"] is None:
        rating="Rating: no ratings yet"
    else:
        rating=f'Rating: {desk["average_rating"]:.1f} ({desk["rating_count"]})'
    text=f'{desk["title"]}\nZone: {desk["zone_title"]}\nPrice: {desk["price"]} somoni\n{rating}'
    await callback.message.answer(text,reply_markup=desk_card_keyboard(desk_id))
    await callback.answer()

@router.callback_query(F.data.startswith("rate:"))
async def rate_desk(callback:CallbackQuery,pool):
    parts=callback.data.split(":")
    desk_id=int(parts[1])
    stars=int(parts[2])
    result=await save_rating(pool,callback.from_user.id,desk_id,stars)
    if result is None:
        await callback.answer("You can't rate it: you have no visit.")
    else:
        await callback.answer(f"Your rating: {stars}")
