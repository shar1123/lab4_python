# Импортируем библиотеку для Telegram-бота
import telebot

# Импортируем модуль для кнопок
from telebot import types

# Вставляем сюда токен, который получили у BotFather
TOKEN = "8673707054:AAHroMW0Q_pL0WTyFckQA_7hb-rgVEIW_rE"

# Создаём объект бота
bot = telebot.TeleBot(TOKEN)

# Функция создаёт клавиатуру с кнопками
def keyboard():
    # Создаём клавиатуру
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    # Первая кнопка
    button1 = types.KeyboardButton("Конвертировать число")
    # Вторая кнопка
    button2 = types.KeyboardButton("/help")
    # Добавляем кнопки на экран
    kb.add(button1, button2)
    # Возвращаем готовую клавиатуру
    return kb

# Команда /start, срабатывает при запуске бота
@bot.message_handler(commands=['start'])
def start(message):
    # Получаем имя пользователя
    user_name = message.from_user.first_name
    # Отправляем приветствие
    bot.send_message(
        message.chat.id,
        f"Здравствуйте, {user_name}!\n"
        f"Я Telegram Bot.\n"
        f"Перевожу десятичные числа в бинарный код.",
        reply_markup=keyboard()
    )

# Команда /help, показывает помощь пользователю
@bot.message_handler(commands=['help'])
def help_command(message):
    bot.send_message(
        message.chat.id,
        "Инструкция:\n\n"
        "1. Нажмите кнопку 'Конвертировать число'\n"
        "2. Введите целое число\n"
        "3. Получите результат\n\n"
        "Пример:\n"
        "5 = 101"
    )

# Если нажали кнопку "Конвертировать число"
@bot.message_handler(
    func=lambda message:
    message.text == "Конвертировать число"
)
def ask_number(message):
    # Просим пользователя ввести число
    msg = bot.send_message(
        message.chat.id,
        "Введите целое десятичное число:"
    )
    # Следующее сообщение передаём в функцию convert
    bot.register_next_step_handler(msg, convert)


# Функция перевода числа в бинарный код
def convert(message):
    try:
        # Преобразуем текст в число
        number = int(message.text)
        # Переводим число в бинарный формат
        result = bin(number)[2:]
        # Показываем результат
        bot.send_message(
            message.chat.id,
            f"Десятичное число: {number}\n"
            f"Бинарный код: {result}",
            reply_markup=keyboard()
        )
    # Если пользователь ввёл не число
    except ValueError:
        bot.send_message(
            message.chat.id,
            "Ошибка! Нужно ввести целое число.",
            reply_markup=keyboard()
        )
    # Любая другая ошибка
    except Exception:
        bot.send_message(
            message.chat.id,
            "Произошла ошибка. Попробуйте снова.",
            reply_markup=keyboard()
        )


# Если пользователь написал другой текст
@bot.message_handler(content_types=['text'])
def text(message):
    bot.send_message(
        message.chat.id,
        "Пожалуйста, используйте кнопки меню.",
        reply_markup=keyboard()
    )


# Бесконечный запуск бота
print("Бот запущен...")
bot.infinity_polling()