import os
import re

from ukrainian_tts.tts import TTS, Voices, Stress
import disnake
from disnake.ext import commands
from disnake import Intents
tts = TTS(device="cpu")
intents = disnake.Intents.default()
intents.message_content = True
intents.voice_states = True

bot = commands.Bot(command_prefix="!", intents=intents)

# Глобальна змінна для зберігання стану приєднання до голосового каналу


# Команда !tts
@bot.command(name="join")
async def join(ctx):
    if ctx.author.voice:
        if ctx.voice_client:
            await ctx.voice_client.disconnect()
            await ctx.author.voice.channel.connect()
        else:
            # Приєднуємо бота до каналу
            await ctx.author.voice.channel.connect()
    else:
        await ctx.send("Ви не приєднані до голосового каналу.")
@bot.command(name="tts")
async def tts_command(ctx, *, text):
    global voice_client
    if ctx.author.voice:
        if not ctx.voice_client:
            await ctx.author.voice.channel.connect()
        elif ctx.voice_client is not ctx.author.voice:
            # Приєднуємо бота до каналу
            await ctx.voice_client.disconnect()
            await ctx.author.voice.channel.connect()
        await ctx.send("Формую TTS відповідь, почекайте...")
        # Формуємо текст повідомлення
        #choice = re.search(r"\?", text) is not None
        #if choice:
        #    choice_text = "питає"
        #else:
        #    choice_text = "каже"
        message_text = f"{text}"
        # Викликаємо TTS
        with open(f"{ctx.author}.wav", mode="wb") as file:
            _, output_text = tts.tts(message_text, Voices.Tetiana.value, Stress.Dictionary.value, file)
        # Відтворюємо аудіо
        await ctx.send(f"{ctx.author}:{output_text}")
        try:

            ctx.voice_client.play(disnake.FFmpegPCMAudio(f"{ctx.author}.wav"))
        except disnake.ext.commands.errors.CommandInvokeError as e:
            if "AttributeError: 'NoneType' object has no attribute 'stop'" in e:
                await ctx.author.voice.channel.connect()
            else:
                raise e
    else:
        await ctx.send("Ви не приєднані до голосового каналу.")

@bot.command(name="leave")
async def leave(ctx):
    # Перевіряємо, чи бот приєднаний до голосового каналу
    if ctx.voice_client:
        # Від'єднуємо бота від каналу
        await ctx.voice_client.disconnect()
    else:
        await ctx.send("Бот не приєднаний до голосового каналу.")


bot.run("")
