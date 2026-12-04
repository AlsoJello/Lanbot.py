# Lanbot.py INDEX (discord.py 2.x)
import os
import datetime
import discord
from discord.ext import commands
from discord import app_commands
from dotenv import load_dotenv
from openpyxl import load_workbook

# Load Excel workbook
workbook = load_workbook("UserCommentSheet.xlsx", read_only=False)
sheet = workbook.active

# Load environment variables
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = int(os.getenv("GUILD_ID"))  # Ensure this is an int
OWNER_ID = 268134373558190090  # Replace with your Discord ID

# Set intents
intents = discord.Intents.default()
intents.message_content = True  # Needed to read messages
intents.members = True          # Needed for member-related actions

# Create bot
bot = commands.Bot(command_prefix="*", intents=intents)
tree = bot.tree  # For slash commands

# ----------------- SLASH COMMANDS -----------------

@tree.command(name="slap", description="Message another user")
@app_commands.describe(
    recipient="The user to slap",
    message="Message to send",
    attachment="Optional attachment"
)
async def slap(interaction: discord.Interaction, recipient: discord.User, message: str, attachment: discord.Attachment = None):
    now = datetime.datetime.now()
    embed = discord.Embed(
        title=message,
        color=discord.Colour.blurple()
    )
    embed.set_author(name="You've been sent the following message:", icon_url="https://i.imgur.com/0dzewbq.gif")
    embed.set_footer(text=f'Lanbot.py • Today at {now.strftime("%H:%M")}')
    
    if attachment:
        embed.set_image(url=attachment.url)
        embed.add_field(name="Warning!", value="Download attachments at your own risk", inline=False)
        embed.add_field(name="Download Url", value=attachment.url, inline=False)
    
    try:
        await recipient.send(embed=embed)
        await interaction.response.send_message("Slapped!", ephemeral=True)
        print(f'{interaction.user} sent {recipient} the message: {message} with attachment: {attachment}')
    except:
        await interaction.response.send_message("Slap failed! The selected user may have blocked the bot.", ephemeral=True)

# ----------------- Easy Embed -----------------

@tree.command(name="easyembed", description="Create an embed easily")
@app_commands.describe(
    embedtitle="Title of the embed",
    embeddescription="Description of the embed",
    image="Optional image attachment"
)
async def easy_embed(interaction: discord.Interaction, embedtitle: str, embeddescription: str, image: discord.Attachment = None):
    now = datetime.datetime.now()
    embed = discord.Embed(
        title=embedtitle,
        description=embeddescription,
        color=discord.Colour.blurple()
    )
    if image:
        embed.set_image(url=image.url)
    else:
        embed.set_image(url="https://i.imgur.com/0dzewbq.gif")
    
    embed.set_author(name=f"{interaction.user}", icon_url="https://i.imgur.com/0dzewbq.gif")
    embed.set_footer(text=f'Lanbot.py • Today at {now.strftime("%H:%M")}')
    
    await interaction.response.send_message("Embed created!", ephemeral=True)
    await interaction.followup.send(embed=embed)

# ----------------- Stop Bot -----------------

@tree.command(name="stop", description="Shuts down the bot")
async def stop_bot(interaction: discord.Interaction):
    if interaction.user.id == OWNER_ID:
        await interaction.response.send_message("Bot turning off", ephemeral=True)
        await bot.close()
    else:
        await interaction.response.send_message("Only the owner can use this command!", ephemeral=True)

# ----------------- Comment User -----------------

@tree.command(name="comment", description="Comment on a user")
@app_commands.describe(
    user="The user to comment on",
    comment="Your comment"
)
async def comment_user(interaction: discord.Interaction, user: discord.User, comment: str):
    # Find or create user row
    indexSheet = sheet["A1"].value
    desiredRow = 0
    for i in range(1, int(indexSheet) + 1):
        locateSheet = f"A{i}"
        if sheet[locateSheet].value == user.name:
            desiredRow = i
            break
        if sheet[locateSheet].value is None:
            sheet[locateSheet] = user.name
            desiredRow = i
            sheet["A1"] = int(indexSheet) + 1
            break
    
    # Shift comments
    sheet[f"D{desiredRow}"] = sheet[f"C{desiredRow}"].value
    sheet[f"C{desiredRow}"] = sheet[f"B{desiredRow}"].value
    sheet[f"B{desiredRow}"] = comment
    workbook.save("UserCommentSheet.xlsx")
    
    # Send DM to user
    try:
        embed = discord.Embed(
            title=f"{user.name}'s Profile:",
            color=discord.Colour.blurple()
        )
        embed.add_field(name=":one: Newest", value=sheet[f"B{desiredRow}"].value, inline=False)
        embed.add_field(name=":two:", value=sheet[f"C{desiredRow}"].value, inline=False)
        embed.add_field(name=":three: Oldest", value=sheet[f"D{desiredRow}"].value, inline=False)
        embed.set_thumbnail(url=user.display_avatar.url)
        embed.set_author(name="Comments are kept anonymous!", icon_url="https://i.imgur.com/0dzewbq.gif")
        now = datetime.datetime.now()
        embed.set_footer(text=f'Lanbot.py only saves the latest 3 comments • Today at {now.strftime("%H:%M")}')
        
        await user.send("A user has commented on your profile!", embed=embed)
        print(f"{interaction.user} commented \"{comment}\" on {user.name}'s profile")
        await interaction.response.send_message(f"Comment added for <@{user.id}>", ephemeral=True)
    except:
        print("Error informing user about comment.")
        await interaction.response.send_message(f"There was an error commenting on <@{user.id}>'s profile", ephemeral=True)

# ----------------- View Comments -----------------

@tree.command(name="viewcomments", description="View the comments on a user")
@app_commands.describe(user="The user to view comments for")
async def view_comments(interaction: discord.Interaction, user: discord.User):
    indexSheet = sheet["A1"].value
    desiredRow = 0
    found = False
    for i in range(1, int(indexSheet) + 1):
        if sheet[f"A{i}"].value == user.name:
            desiredRow = i
            found = True
            break
    if not found:
        await interaction.response.send_message(f"<@{user.id}> has no comments.", ephemeral=True)
        return

    now = datetime.datetime.now()
    embed = discord.Embed(
        title=f"{user.name}'s Profile:",
        color=discord.Colour.blurple()
    )
    embed.add_field(name=":one: Newest", value=sheet[f"B{desiredRow}"].value, inline=False)
    embed.add_field(name=":two:", value=sheet[f"C{desiredRow}"].value, inline=False)
    embed.add_field(name=":three: Oldest", value=sheet[f"D{desiredRow}"].value, inline=False)
    embed.set_thumbnail(url=user.display_avatar.url)
    embed.set_author(name="Lanbot.py Profile Pages", icon_url="https://i.imgur.com/0dzewbq.gif")
    embed.set_footer(text=f'Lanbot.py only saves the latest 3 comments • Today at {now.strftime("%H:%M")}')
    
    await interaction.response.send_message(f"Here's <@{user.id}>'s profile", ephemeral=True)
    await interaction.followup.send(embed=embed)

# ----------------- On Ready -----------------

@bot.event
async def on_ready():
    print(f'{bot.user} has connected to Discord!')
    await bot.change_presence(activity=discord.Activity(type=discord.ActivityType.watching, name="bleach"), status=discord.Status.idle)
    await tree.sync(guild=discord.Object(id=GUILD_ID))  # Sync slash commands for your guild

# ----------------- Run Bot -----------------

bot.run(TOKEN)
