from aiogram.types import ReplyKeyboardMarkup,KeyboardButton,InlineKeyboardMarkup,InlineKeyboardButton

def cancel_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text="Cancel")]],
        resize_keyboard=True
    )

def main_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Catalog"),KeyboardButton(text="My visits")],
            [KeyboardButton(text="Profile"),KeyboardButton(text="Reports")]
        ],
        resize_keyboard=True
    )

def cities_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Dushanbe",callback_data="city:Dushanbe")],
        [InlineKeyboardButton(text="Khujand",callback_data="city:Khujand")],
        [InlineKeyboardButton(text="Bokhtar",callback_data="city:Bokhtar")],
        [InlineKeyboardButton(text="Kulob",callback_data="city:Kulob")]
    ])

def zones_keyboard(zones):
    buttons=[]
    for zone in zones:
        buttons.append([InlineKeyboardButton(
            text=f'{zone["title"]} ({zone["desk_count"]})',
            callback_data=f'zone:{zone["id"]}'
        )])
    return InlineKeyboardMarkup(inline_keyboard=buttons)

def desks_keyboard(desks):
    buttons=[]
    for desk in desks:
        buttons.append([InlineKeyboardButton(
            text=f'{desk["title"]} - {desk["price"]} somoni',
            callback_data=f'desk:{desk["id"]}'
        )])
    return InlineKeyboardMarkup(inline_keyboard=buttons)

def desk_card_keyboard(desk_id):
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Book",callback_data=f"book:{desk_id}")],
        [
            InlineKeyboardButton(text="1",callback_data=f"rate:{desk_id}:1"),
            InlineKeyboardButton(text="2",callback_data=f"rate:{desk_id}:2"),
            InlineKeyboardButton(text="3",callback_data=f"rate:{desk_id}:3"),
            InlineKeyboardButton(text="4",callback_data=f"rate:{desk_id}:4"),
            InlineKeyboardButton(text="5",callback_data=f"rate:{desk_id}:5")
        ]
    ])

def confirm_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Confirm",callback_data="visit_confirm")]
    ])

def cancel_visit_keyboard(visit_id):
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Cancel visit",callback_data=f"visit_cancel:{visit_id}")]
    ])

def reports_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Top 3",callback_data="report:top3")],
        [InlineKeyboardButton(text="No visits",callback_data="report:no_visits")],
        [InlineKeyboardButton(text="Expensive",callback_data="report:expensive")],
        [InlineKeyboardButton(text="Best clients",callback_data="report:best_clients")]
    ])
