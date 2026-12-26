ЭКЗАМЕН НЕДЕЛИ 3 — ВАРИАНТ 6
Telegram-бот «Коворкинг»

СТРУКТУРА
- main.py — запуск бота и один пул PostgreSQL
- config.py — чтение .env
- states.py — состояния форм
- keyboards.py — клавиатуры
- handlers/ — обработчики по темам
- database/ — создание таблиц и SQL-запросы

ЗАПУСК В WINDOWS / VS CODE

1. Откройте терминал в папке coworking_bot.
2. Создайте виртуальное окружение:
   py -m venv venv
3. Активируйте:
   .\venv\Scripts\activate
4. Установите библиотеки:
   py -m pip install -r requirements.txt
5. Создайте базу coworking_db в pgAdmin.
6. Скопируйте .env.example в файл .env.
7. В .env укажите BOT_TOKEN и DATABASE_URL.
8. Запустите:
   py main.py

После первого запуска бот сам создаст таблицы.
Начальные данные из задания 2 нужно выполнить в Query Tool pgAdmin.

ВАЖНО
Не отправляйте файл .env преподавателю.
Не добавляйте в архив venv и __pycache__.
