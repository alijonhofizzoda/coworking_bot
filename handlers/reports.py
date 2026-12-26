from aiogram import Router,F
from aiogram.types import Message,CallbackQuery

from keyboards import reports_keyboard
from database.report_repo import top_three,no_visits,expensive,best_clients

router=Router()

@router.message(F.text=="Reports")
async def reports(message:Message):
    await message.answer("Choose a report:",reply_markup=reports_keyboard())

@router.callback_query(F.data.startswith("report:"))
async def show_report(callback:CallbackQuery,pool):
    report=callback.data.split(":")[1]
    if report=="top3":
        rows=await top_three(pool)
        title="Top 3:"
        lines=[f'{i}. {row["title"]} - {row["total_hours"]} hours' for i,row in enumerate(rows,1)]
    elif report=="no_visits":
        rows=await no_visits(pool)
        title="No visits:"
        lines=[f'{row["title"]} ({row["zone_title"]})' for row in rows]
    elif report=="expensive":
        rows=await expensive(pool)
        title="Expensive:"
        lines=[f'{row["title"]} - {row["price"]} somoni ({row["zone_title"]})' for row in rows]
    else:
        rows=await best_clients(pool)
        title="Best clients:"
        lines=[f'{row["name"]} - {row["spent"]} somoni' for row in rows]
    if not lines:
        await callback.message.answer("No data yet.")
    else:
        await callback.message.answer(title+"\n"+"\n".join(lines))
    await callback.answer()
