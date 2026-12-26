from aiogram import Router,F
from aiogram.filters import CommandStart
from aiogram.types import Message,CallbackQuery
from aiogram.fsm.context import FSMContext

from states import RegistrationStates
from keyboards import cancel_keyboard,cities_keyboard,main_keyboard
from database.user_repo import get_user,add_user

router=Router()

@router.message(CommandStart())
async def start(message:Message,state:FSMContext,pool):
    await state.clear()
    user=await get_user(pool,message.from_user.id)
    if user:
        await message.answer(
            f"Welcome back, {user['name']}!",
            reply_markup=main_keyboard()
        )
    else:
        await state.set_state(RegistrationStates.name)
        await message.answer(
            "Welcome to Work Place! What is your name?",
            reply_markup=cancel_keyboard()
        )

@router.message(RegistrationStates.name,F.text=="Cancel")
async def cancel_registration(message:Message,state:FSMContext):
    await state.clear()
    await message.answer("Canceled. Send /start to register.",reply_markup=main_keyboard())

@router.message(RegistrationStates.name)
async def get_name(message:Message,state:FSMContext):
    if len(message.text or "")>50:
        await message.answer("Too long. Maximum 50 letters.")
        return
    if not message.text or message.text=="Cancel":
        await message.answer("Please answer the question above or press Cancel.")
        return
    await state.update_data(name=message.text)
    await state.set_state(RegistrationStates.city)
    await message.answer("Choose your city:",reply_markup=cities_keyboard())

@router.callback_query(RegistrationStates.city,F.data.startswith("city:"))
async def get_city(callback:CallbackQuery,state:FSMContext,pool):
    city=callback.data.split(":")[1]
    data=await state.get_data()
    await add_user(pool,callback.from_user.id,data["name"],city)
    await state.clear()
    await callback.message.answer(
        f"Nice to meet you, {data['name']}!",
        reply_markup=main_keyboard()
    )
    await callback.answer()
