#---------------------------[importing stuff]---------------------------
import discord
from discord import Intents
import os
from discord.app_commands import allowed_installs
import random

#---------------------------[intialising stuff]---------------------------
intents = Intents.all()
client = discord.Client(intents=intents)
token = os.getenv('TOKEN')  # Retrieve bot token

#---------------------------[images]---------------------------
file_1 = [discord.File('images/image_1.png')]


#---------------------------[main code]---------------------------
@client.event
async def on_ready():
    print('We have logged in as {0.user}'.format(client))


@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.startswith(
            '/DaTranslator') or message.content.startswith('!DaTranslator'):
        await message.channel.send(
            'What would you like to do?\nOptions:\n1. Translate From English to DaLanguage\n2. Translate From DaLanguage to English\n3. Quit\n'
        )

        def check_response(m):
            return m.author == message.author and m.channel == message.channel

        input = ""
        input = await client.wait_for('message', check=check_response)
        if input.content == '1':
            await message.channel.send('Please provide the text to translate:')
            input = await client.wait_for('message', check=check_response)
            input = input.content.replace(" ", "Da")
            await message.channel.send("Da" + input)

        elif input.content == '2':
            await message.channel.send('Please provide the text to translate:')
            input = await client.wait_for('message', check=check_response)
            input = input.content.replace("Da", " ")
            await message.channel.send(input)
        elif input.content == '3':
            return
    #if message.content.stwat
    if message.content.startswith('!pettasha') or message.content.startswith('/pettasha'):
        random_number = random.randint(1, 4)
        if random_number == 1:
            try:
                file_1 = discord.File('images/image_1.png')
                await message.channel.send('hello1\n', file=file_1)
            except FileNotFoundError:
                await message.channel.send(
                    "The specified image file was not found!")
        elif random_number == 2:
            try:
                file_1 = discord.File('images/image_1.png')
                await message.channel.send('hello2\n', file=file_1)
            except FileNotFoundError:
                await message.channel.send(
                    "The specified image file was not found!")
        elif random_number == 3:
            try:
                file_1 = discord.File('images/image_1.png')
                await message.channel.send('hello3\n', file=file_1)
            except FileNotFoundError:
                await message.channel.send(
                    "The specified image file was not found!")
        elif random_number == 4:
            try:
                file_1 = discord.File('images/image_1.png')
                await message.channel.send('hello4\n', file=file_1)
            except FileNotFoundError:
                await message.channel.send(
                    "The specified image file was not found!")
    if message.content.startswith('crazy'):
        await message.channel.send("Cwazy? I was cwazy once. They locked me in a room. A rubber room. A rubber room with rats. And rats make me cwazy. Cwazy?")
    if message.content.startswith('/help') or message.content.startswith('!help'):
        await message.channel.send('commands:\n!DaTranslator or /DaTranslator : Starts the translator code\n!pettasha : this will pet tasha (virtualy)\n')
if not token:
    print("Error: Bot token not found. Make sure the .env file exists and contains the 'TOKEN' variable.")
    exit(1)

try:
    client.run(token)
except Exception as e:
    print(f"An error occurred while running the bot: {e}")


