from aiogram.fsm.state import State,StatesGroup

class RegistrationStates(StatesGroup):
    name=State()
    city=State()

class VisitStates(StatesGroup):
    hours=State()
    confirm=State()
