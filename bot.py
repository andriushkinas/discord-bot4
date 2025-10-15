import os
import discord

intents = discord.Intents.default()
client = discord.Client(intents=intents)

# Event'as, kuris praneša, kai botas prisijungia
@client.event
async def on_ready():
    print(f"🤖 {client.user} prisijungė prie Discord!")

# Token paimamas iš aplinkos kintamojo
TOKEN = os.getenv("DISCORD_TOKEN")

# Paleidžiam botą
client.run(TOKEN)
