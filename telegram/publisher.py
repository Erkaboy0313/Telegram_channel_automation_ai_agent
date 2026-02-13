from aiogram import Bot

class TelegramPublisher:
    def __init__(self, bot: Bot, channel_id: str):
        self.bot = bot
        self.channel_id = channel_id

    async def publish_post(self, post: str):
        # Sends post to channel
        await self.bot.send_message(
            chat_id=self.channel_id,
            text=post,
            
        )
    
    async def close(self):
        await self.bot.session.close()