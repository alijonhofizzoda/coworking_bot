from aiogram import Router,F
from aiogram.types import Message,CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State
from aiogram.filters import StateFilter

from keyboards import main_keyboard
from states import RegistrationStates,VisitStates

router=Router()

@router.message(F.text=="Cancel")
async def cancel_form(message:Message,state:FSMContext):
    current=await state.get_state()
    await state.clear()
    if current in [RegistrationStates.name.state,RegistrationStates.city.state]:
        await message.answer("Canceled. Send /start to register.",reply_markup=main_keyboard())
    else:
        await message.answer("Canceled.",reply_markup=main_keyboard())

@router.message(StateFilter(RegistrationStates.name,RegistrationStates.city,VisitStates.hours,VisitStates.confirm))
async def wrong_form_answer(message:Message):
    await message.answer("Please answer the question above or press Cancel.")

@router.message(StateFilter(None))
async def unknown_message(message:Message):
    await message.answer("I do not understand. Send /start")

@router.callback_query()
async def unknown_callback(callback:CallbackQuery):
    await callback.answer("This button does not work now.")
