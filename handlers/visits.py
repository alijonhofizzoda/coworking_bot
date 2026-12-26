from aiogram import Router,F
from aiogram.types import Message,CallbackQuery
from aiogram.fsm.context import FSMContext

from states import VisitStates
from keyboards import cancel_keyboard,confirm_keyboard,main_keyboard,cancel_visit_keyboard
from database.user_repo import get_user
from database.catalog_repo import get_desk
from database.visit_repo import add_visit,get_visits,cancel_visit

router=Router()

@router.callback_query(F.data.startswith("book:"))
async def book(callback:CallbackQuery,state:FSMContext,pool):
    user=await get_user(pool,callback.from_user.id)
    if not user:
        await callback.answer("Please register first: /start",show_alert=True)
        return
    desk_id=int(callback.data.split(":")[1])
    desk=await get_desk(pool,desk_id)
    await state.update_data(desk_id=desk_id,desk_title=desk["title"],price=desk["price"])
    await state.set_state(VisitStates.hours)
    await callback.message.answer("How many hours?",reply_markup=cancel_keyboard())
    await callback.answer()

@router.message(VisitStates.hours,F.text=="Cancel")
async def cancel_booking(message:Message,state:FSMContext):
    await state.clear()
    await message.answer("Canceled.",reply_markup=main_keyboard())

@router.message(VisitStates.hours)
async def get_hours(message:Message,state:FSMContext):
    try:
        hours=int(message.text)
    except (ValueError,TypeError):
        await message.answer("Please write a number from 1 to 12.")
        return
    if hours<1 or hours>12:
        await message.answer("Please write a number from 1 to 12.")
        return
    data=await state.get_data()
    await state.update_data(hours=hours)
    await state.set_state(VisitStates.confirm)
    await message.answer(
        f'{data["desk_title"]}\nHours: {hours}\nTotal: {hours*data["price"]} somoni',
        reply_markup=confirm_keyboard()
    )

@router.callback_query(VisitStates.confirm,F.data=="visit_confirm")
async def confirm_visit(callback:CallbackQuery,state:FSMContext,pool):
    data=await state.get_data()
    visit_id=await add_visit(pool,callback.from_user.id,data["desk_id"],data["hours"])
    await state.clear()
    await callback.message.answer(
        f"Your visit {visit_id} is saved.",
        reply_markup=main_keyboard()
    )
    await callback.answer()

@router.message(F.text=="My visits")
async def my_visits(message:Message,pool):
    user=await get_user(pool,message.from_user.id)
    if not user:
        await message.answer("Please register first: /start")
        return
    visits=await get_visits(pool,message.from_user.id)
    if not visits:
        await message.answer("You have no visits.")
        return
    for visit in visits:
        text=f'Visit {visit["id"]}: {visit["title"]}\nHours: {visit["hours"]}\nTotal: {visit["total"]} somoni\nStatus: {visit["status"]}'
        markup=cancel_visit_keyboard(visit["id"]) if visit["status"]=="new" else None
        await message.answer(text,reply_markup=markup)

@router.callback_query(F.data.startswith("visit_cancel:"))
async def cancel_my_visit(callback:CallbackQuery,pool):
    visit_id=int(callback.data.split(":")[1])
    result=await cancel_visit(pool,visit_id,callback.from_user.id)
    if result is None:
        await callback.answer("This visit is not new.")
    else:
        await callback.message.edit_text(f"Visit {visit_id} is canceled.")
        await callback.answer()
