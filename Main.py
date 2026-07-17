import discord
from discord.ext import commands
import asyncio
import os
from dotenv import load_dotenv

load_dotenv()

intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
print(f'✅ Bot is online as {bot.user}')

@bot.command(name='setup')
@commands.has_permissions(administrator=True)
async def setup_server(ctx):
guild = ctx.guild
if guild.name != "DonutSMP // Market":
await ctx.send("❌ Rename your server to **DonutSMP // Market** first!")
return

await ctx.send("🚀 Setting up DonutSMP // Market...")

# Roles
roles = [
("🍩 Owner", discord.Color.from_rgb(255, 105, 180)),
("🛡️ Admin", discord.Color.red()),
("👮 Moderator", discord.Color.blue()),
("✅ Verified", discord.Color.green()),
("💰 Buyer", discord.Color.gold()),
("📦 Seller", discord.Color.purple()),
]

created_roles = {}
for name, color in roles:
role = await guild.create_role(name=name, color=color, hoist=True)
created_roles[name] = role

# Categories & Channels (simplified for hosting)
categories = ["📢 INFORMATION", "💬 GENERAL", "🛒 MARKETPLACE", "🎮 DONUTSMP", "🔧 SUPPORT"]
for cat_name in categories:
await guild.create_category(cat_name)

await ctx.send("✅ Setup complete! Run `!help_setup` for commands.")

bot.run(os.getenv('MTUyNzc5NDcxMjE4MDk1MzEyOA.Gh6ckK.NQk9B1J6wW_sLMQXjyCWz0a6r8sGuU03UEPStA'))
