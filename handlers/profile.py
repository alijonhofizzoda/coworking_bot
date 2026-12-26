from aiogram import Router,F
from aiogram.types import Message

from database.user_repo import get_user
from database.profile_repo import get_profile

router=Router()

@router.message(F.text=="Profile")
async def profile(message:Message,pool):
    user=await get_user(pool,message.from_user.id)
    if not user:
        await message.answer("Please register first: /start")
        return
    data=await get_profile(pool,message.from_user.id)
    await message.answer(
        f'Name: {data["name"]}\nCity: {data["city"]}\nVisits: {data["visit_count"]}\nSpent: {data["spent"]} somoni'
    )
