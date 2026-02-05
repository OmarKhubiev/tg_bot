import logging
import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import ReplyKeyboardRemove
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties

# ================== НАСТРОЙКИ ==================
# Замените на токен вашего бота
BOT_TOKEN = "8516122332:AAF-agQQYq3FL0sd1jhJIJaC6_HCPMvKK58"

# ID вашего телеграм-аккаунта для получения заявок
ADMIN_ID = "129788239"  # Замените на ваш ID (можно узнать у @userinfobot)

# Ссылки (легко менять)
TELEGRAPH_LINK = "https://telegra.ph/Otzyvy-07-06-6"  # Ссылка на отзывы
TELEGRAM_LINK = "https://t.me/ssylkanamenya"  # Ваш телеграм
VK_LINK = "https://vk.com/chemistry__is__life"  # Ваш ВК
STUDENT_CHAT_LINK = "https://t.me/sobakeny_pavlova"  # Чат для студентов

# Тексты (легко менять)
TEXTS = {
    "start": "Привет! Меня зовут Омар и помогаю медикам победить химию. Выбери, что интересует:",
    "about": """Меня зовут Омар и за 6 лет своего опыта я подготовил уже пару сотен учеников к экзаменам и пересдачам по ХИМИИ и БИОХИМИИ. Я ГАРАНТИРУЮ, что объясню тебе так, чтобы ты понял и сдал свой предмет.

Парочку моих кейсов:
✅Первокурсница, через 4 недели вторая пересдача, очень низкий уровень -> Экзамен успешно сдан, продолжили заниматься, без проблем закрыла все остальные виды химии и успешно закончила вуз
✅Студент после колледжа, давно забывший химию, пересдача. Как итог - сданный экзамен, отличная учёба на 2 курсе и перевод на бюджет. Я тоже был впечатлён

А теперь пару слов обо мне:
- Кандидат химических наук (практически)
- Действующий преподаватель
- Автор научных статей, курсов и методических материалов
- Человек, который умеет объяснять так, чтобы было понятно!

Запишись на пробный урок, на котором:
1. Разберем твою самую больную тему
2. Выберем оптимальный путь подготовки
3. Наметим четкий план

Не ждите, пока паника станет критической. Первый шаг к решению - бесплатный и ни к чему не обязывает.""",
    "photo": "https://ibb.co/XrM1t4w5",  # Ссылка на ваше фото
    "socials": """Вы можете написать мне напрямую или присоединиться к нашему чату! 💬

В чате для студентов-медиков вы сможете:
• Спросить совета по учебе
• Поделиться опытом
• Найти единомышленников
• Получить поддержку

🎙️ *Также в планах:*
- Интервью с ординаторами
- Тематические подкасты
- Разбор сложных случаев

Присоединяйтесь, чтобы понять, какое направление медицины вам наиболее интересно! 👨‍⚕️👩‍⚕️""",
    "reg_name": "Отлично! Для записи на пробный урок введите ваше имя:",
    "reg_course": "На каком вы курсе?",
    "reg_subject": "Что конкретно хотите подтянуть? (например, органическая химия, биохимия, общая химия)",
    "reg_complete": "Спасибо! Я получил вашу заявку и скоро свяжусь с вами для уточнения деталей.",
    "reg_admin": "НОВАЯ ЗАЯВКА НА ПРОБНЫЙ УРОК!\n\n"
}

# ================== ИНИЦИАЛИЗАЦИЯ ==================
logging.basicConfig(level=logging.INFO)
bot = Bot(
    token=BOT_TOKEN,
    default=DefaultBotProperties(parse_mode=ParseMode.HTML)
)
storage = MemoryStorage()
dp = Dispatcher(storage=storage)

# ================== МАШИНА СОСТОЯНИЙ ==================


class RegistrationStates(StatesGroup):
    name = State()
    course = State()
    subject = State()

# ================== КЛАВИАТУРЫ ==================


def get_main_keyboard():
    keyboard = [
        [types.KeyboardButton(text="👨‍🏫 Обо мне")],
        [types.KeyboardButton(text="⭐ Отзывы учеников")],
        [types.KeyboardButton(text="🌐 Социальные сети")],
        [types.KeyboardButton(text="📝 Записаться на пробный урок")]
    ]
    return types.ReplyKeyboardMarkup(
        keyboard=keyboard,
        resize_keyboard=True
    )


def get_back_keyboard(with_registration=False):
    keyboard = []
    if with_registration:
        keyboard.append([types.KeyboardButton(
            text="📝 Записаться на пробный урок")])
    keyboard.append([types.KeyboardButton(text="⬅️ Назад")])
    return types.ReplyKeyboardMarkup(
        keyboard=keyboard,
        resize_keyboard=True
    )


def get_socials_keyboard():
    buttons = [
        [types.InlineKeyboardButton(
            text="💬 Написать в Telegram", url=TELEGRAM_LINK)],
        [types.InlineKeyboardButton(text="🔵 Написать ВКонтакте", url=VK_LINK)],
        [types.InlineKeyboardButton(
            text="👥 Чат для студентов-медиков", url=STUDENT_CHAT_LINK)]
    ]
    return types.InlineKeyboardMarkup(inline_keyboard=buttons)


def get_reviews_keyboard():
    buttons = [
        [types.InlineKeyboardButton(
            text="📖 Читать отзывы", url=TELEGRAPH_LINK)]
    ]
    return types.InlineKeyboardMarkup(inline_keyboard=buttons)

# ================== ОБРАБОТЧИКИ ==================


@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(TEXTS["start"], reply_markup=get_main_keyboard())


@dp.message(F.text == "⬅️ Назад")
async def cmd_back(message: types.Message):
    await message.answer(TEXTS["start"], reply_markup=get_main_keyboard())


@dp.message(F.text == "👨‍🏫 Обо мне")
async def cmd_about(message: types.Message):
    # Отправляем фото с текстом
    await message.answer_photo(
        photo=TEXTS["photo"],
        caption=TEXTS["about"],
        reply_markup=get_back_keyboard(with_registration=True)
    )


@dp.message(F.text == "⭐ Отзывы учеников")
async def cmd_reviews(message: types.Message):
    await message.answer(
        "Больше отзывов моих учеников можно почитать на Telegra.ph:",
        reply_markup=get_reviews_keyboard()
    )
    # Добавляем небольшую задержку перед показом основного меню
    await asyncio.sleep(0.5)
    await message.answer("Выберите следующий пункт:", reply_markup=get_main_keyboard())


@dp.message(F.text == "🌐 Социальные сети")
async def cmd_socials(message: types.Message):
    await message.answer(
        TEXTS["socials"],
        reply_markup=get_socials_keyboard()
    )
    await asyncio.sleep(0.5)
    await message.answer("Выберите следующий пункт:", reply_markup=get_main_keyboard())


@dp.message(F.text == "📝 Записаться на пробный урок")
async def cmd_register(message: types.Message, state: FSMContext):
    await message.answer(TEXTS["reg_name"], reply_markup=ReplyKeyboardRemove())
    await state.set_state(RegistrationStates.name)


@dp.message(RegistrationStates.name)
async def process_name(message: types.Message, state: FSMContext):
    await state.update_data(
        name=message.text,
        user_id=message.from_user.id,
        username=message.from_user.username
    )
    await message.answer(TEXTS["reg_course"])
    await state.set_state(RegistrationStates.course)


@dp.message(RegistrationStates.course)
async def process_course(message: types.Message, state: FSMContext):
    await state.update_data(course=message.text)
    await message.answer(TEXTS["reg_subject"])
    await state.set_state(RegistrationStates.subject)


@dp.message(RegistrationStates.subject)
async def process_subject(message: types.Message, state: FSMContext):
    data = await state.get_data()
    data['subject'] = message.text

    # Формируем сообщение для админа
    username = data.get('username', 'нет')
    admin_message = (
        f"{TEXTS['reg_admin']}"
        f"Имя: {data['name']}\n"
        f"Курс: {data['course']}\n"
        f"Цель: {data['subject']}\n"
        f"Username: @{username if username else 'нет'}\n"
        f"Ссылка: tg://user?id={data['user_id']}"
    )

    # Отправляем админу
    try:
        await bot.send_message(ADMIN_ID, admin_message)
        logging.info(f"Заявка отправлена админу: {data['name']}")
    except Exception as e:
        logging.error(f"Ошибка отправки админу: {e}")

    await message.answer(TEXTS["reg_complete"], reply_markup=get_main_keyboard())
    await state.clear()

# Обработчик для любых других сообщений


@dp.message()
async def handle_other_messages(message: types.Message):
    # Если пользователь просто написал текст вне контекста регистрации
    await message.answer("Пожалуйста, выберите одну из опций меню:", reply_markup=get_main_keyboard())

# ================== ЗАПУСК ==================


async def main():
    logging.info("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())
