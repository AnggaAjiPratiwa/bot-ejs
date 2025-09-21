import os
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="?pengumuman ", intents=intents)

# Ganti dengan ID channel pengumuman servermu
CHANNEL_PENGUMUMAN = 1403431811417374841  # <-- ganti angka ini dengan channel ID pengumuman

@bot.event
async def on_ready():
    print(f"✅ Bot sudah login sebagai {bot.user}")

@bot.command()
@commands.has_permissions(administrator=True)  # hanya admin yang bisa
async def kirim(ctx, *, isi_pengumuman: str):
    channel = bot.get_channel(CHANNEL_PENGUMUMAN)
    if channel is None:
        await ctx.send("❌ Channel pengumuman tidak ditemukan, cek ID channel!")
        return

    embed = discord.Embed(
        title="📢 Pengumuman Baru!",
        description=isi_pengumuman,
        color=discord.Color.blue()
    )

    # mention @everyone + embed
    await channel.send(content="@everyone", embed=embed)

    # balasan di channel tempat admin ketik command
    await ctx.send("✅ Pengumuman sudah dikirim ke channel pengumuman dengan mention @everyone.")

# Ambil TOKEN dari environment
bot.run(os.environ["TOKEN"])