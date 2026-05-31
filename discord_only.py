from dotenv import load_dotenv
import discord
import os

load_dotenv()

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents = intents)

@client.event

async def on_ready():
    print ('We have logged in as {0.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    if message.content.startswith('$olá'):
        await message.channel.send('olá2')

client.run(os.getenv('MTUxMDYzMjA0MjgxMDA1MjY1OQ.GerJXc.C63mmfg3GFNM8PcMgmucQsDAoT0NFKDJkuiIeo'))
