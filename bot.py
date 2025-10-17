import discord
import os
from discord.ext import commands
from openai import OpenAI
from openai.error import OpenAIError

# Discord bot setup
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

# OpenAI client setup
openai_api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=openai_api_key)

# Environment variable for Discord token
DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    user_msg = message.content.strip()
    if not user_msg:
        return

    try:
        # New OpenAI 1.x way to create a chat completion
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a funny, chill Bangladeshi Discord bot who replies in Banglish (Bangla + English mix)."},
                {"role": "user", "content": user_msg}
            ],
            max_tokens=150
        )

        reply = response.choices[0].message.content
        await message.channel.send(reply)

    except OpenAIError as e:
        await message.channel.send(f"Areh bhai, kichu problem hoise 😅\nError: {e}")
        print("OpenAI Error:", e)
    except Exception as e:
        await message.channel.send(f"Areh bhai, kichu problem hoise 😅\nError: {e}")
        print("Other Error:", e)

# Run the bot
bot.run(DISCORD_TOKEN)
