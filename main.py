# from agent.agent import PostAgent
# from agent.evaluator import Evaluator
# from agent.planner import Planner
# from agent.generator import Generator
# from llm.ollama_client import OllamaClient
# from agent.memory import TopicManager
# from telegram.formatting import format_post_for_telegram
# import asyncio

# from telegram.publisher import TelegramPublisher





# async def run_once():

#     client = OllamaClient()
#     planner = Planner()
#     generator = Generator(client)
#     evaluator = Evaluator(client)
#     topic_manager = TopicManager()

#     agent = PostAgent(
#             planner,
#             generator,
#             evaluator,
#             topic_manager
#         )


#     publisher = TelegramPublisher(TELEGRAM_TOKEN, CHANNEL_ID)

#     try:
#         post = await agent.create_post()
#         if post:
#             await publisher.publish_post(format_post_for_telegram(post))
#     finally:
#         await publisher.close()

# if __name__ == "__main__":
#     asyncio.run(run_once())




import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from aiogram.filters import Command
from apscheduler.schedulers.asyncio import AsyncIOScheduler

from agent.agent import PostAgent
from agent.memory import TopicManager
from agent.planner import Planner
from agent.generator import Generator
from agent.evaluator import Evaluator
from llm.factory import get_llm
from telegram.publisher import TelegramPublisher
from telegram.formatting import format_post_for_telegram
from storage.memory_service import MemoryService
from ai_chat.chat_service import ChatService
from dotenv import load_dotenv
import os
load_dotenv()


# --- Configuration ---
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
CHANNEL_ID = os.getenv("CHANNEL_ID")
DAILY_POST_HOUR = int(os.getenv("DAILY_POST_HOUR", 8))  # default to 8 AM if not set
DAILY_POST_MINUTE = int(os.getenv("DAILY_POST_MINUTE", 0))  # default to 0 minutes if not set
REDIS_URL = os.getenv("REDIS_URL")


# --- Initialize Bot & Dispatcher ---
bot = Bot(token=TELEGRAM_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
dp = Dispatcher()

# --- AI Agent Setup ---
client = get_llm()
planner = Planner()
generator = Generator(client)
evaluator = Evaluator(client)
topic_manager = TopicManager()
agent = PostAgent(planner, generator, evaluator, topic_manager)
publisher = TelegramPublisher(bot, CHANNEL_ID)
memory_service = MemoryService(REDIS_URL)


# --- Telegram Echo Handlers ---
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("Hello! I am your programming assistant bot. Send me any message and I will echo it back.")

@dp.message()
async def echo_message(message: types.Message):
    chat_service = ChatService(client, memory_service)
    user_id = message.from_user.id
    text = message.text

    reply = await chat_service.generate_reply(user_id, text)

    await message.answer(reply)

# --- Scheduled Post Job ---
async def post_job():
    try:
        post = await agent.create_post()
        if post:
            formatted_post = format_post_for_telegram(post)
            await publisher.publish_post(formatted_post)
            print("✅ Post published")
        else:
            print("⚠️ No topics left to post")
    except Exception as e:
        print(f"⚠️ Post job failed: {e}")

# --- Main Runner ---
async def main():
    try:
        # --- Scheduler ---
        scheduler = AsyncIOScheduler()
        scheduler.add_job(post_job, 'cron', hour=DAILY_POST_HOUR, minute=DAILY_POST_MINUTE)  # Run daily at DAILY_POST_HOUR:DAILY_POST_MINUTE
        scheduler.start()
        print(f"Scheduler started: daily posts at {DAILY_POST_HOUR}:{DAILY_POST_MINUTE}")

        # --- Start Bot Polling ---
        print("Bot is running...")
        await dp.start_polling(bot)
    finally:
        await bot.session.close()
        print("Bot session closed.")

# --- Entry Point ---
if __name__ == "__main__":
    asyncio.run(main())