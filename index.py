#Lanbot.py INDEX
import os
import datetime
import discord
import math
import openpyxl
from dotenv import load_dotenv
from discord.ext import commands
from openpyxl import load_workbook
from openpyxl import Workbook

workbook = load_workbook ("UserCommentSheet.xlsx", read_only=False)
sheet = workbook.active

def stop():
   exit

bot = commands.Bot()

load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')
guildId = os.getenv('GUILD_ID')
clientId = os.getenv('GUILD_ID')

intents = discord.Intents.default()
intents.messages = True  # For reading messages and handling commands
intents.guilds = True    # For guild-related events (optional but recommended)
intents.voice_states = True  # For voice channel events

@bot.slash_command(
  name="slap",
  description="Message another user",
  #guild_ids=[guildId, 962348084208234556],
  client_id=[clientId],
)
@discord.option("recipient", type=discord.SlashCommandOptionType.user) # type = str also works
@discord.option("message", type=discord.SlashCommandOptionType.string) # type = str also works
@discord.option("attachment", type=discord.SlashCommandOptionType.attachment, required = False, default = 'empty')

async def slap(
  ctx,
  recipient: str,
  message: str,
  attachment: str,
):
  now = datetime.datetime.now()
  embed = discord.Embed(
    title= message,
    color=discord.Colour.blurple(), # Pycord provides a class with default colors you can choose from
  )
  embed.set_author(name = 'You\'ve been sent the following message:', icon_url='https://i.imgur.com/0dzewbq.gif')
  embed.set_footer(text=f'Lanbot.py • Today at {now.strftime("%H:%M")}')
  if attachment != 'empty':
      embed.set_image(url=attachment)
      embed.add_field(name="Warning!", value="Download attachments at your own risk", inline=False)
      embed.add_field(name="Download Url", value=attachment, inline=False)
  frog = await bot.fetch_user(recipient.id)
  try:
    await frog.send(embed = embed)
    await ctx.respond('Slapped!', ephemeral = True)
    print(f'{ctx.user} has sent {recipient} the message: {message}  with the following attachment: {attachment}')
  except:
     await ctx.respond('Slap failed! The selected user may have blocked the bot.', ephemeral = True)
  


@bot.slash_command(
  name="easyembed",
  description='An easy embed command',
  #guild_ids=[guildId, 962348084208234556],
  client_id=[clientId],
)

@discord.option("embedtitle", type=discord.SlashCommandOptionType.string) # type = str also works
@discord.option("embeddescription", type=discord.SlashCommandOptionType.string) # type = str also works
@discord.option("image", type=discord.SlashCommandOptionType.attachment, required = False, default = 'https://i.imgur.com/0dzewbq.gif')

async def easy_embed(  ctx,
  embedtitle: str,
  embeddescription: str,
  image: str,
                     ): 
    print(image)
    now = datetime.datetime.now()
    embed = discord.Embed(
        title=embedtitle,
        description=embeddescription,
        color=discord.Colour.blurple(), # Pycord provides a class with default colors you can choose from
    )
    embed.set_image(url=image)
    embed.set_author(name = f'{ctx.user}', icon_url='https://i.imgur.com/0dzewbq.gif')
    embed.set_footer(text=f'Lanbot.py • Today at {now.strftime("%H:%M")}')
    
    await ctx.respond('Embed created!', ephemeral = True)
    await ctx.send(embed = embed)

@bot.slash_command(
  name="stop",
  description='Shuts down the bot',
  #guild_ids=[guildId, 962348084208234556],
  client_id=[clientId],
)

async def stop(ctx): 
    if ctx.user.id == 268134373558190090:
      await ctx.respond('Bot turning off', ephemeral = True)
      stop()
    else:
       await ctx.respond('Only the owner can use this command!', ephemeral = True)


@bot.slash_command(
  name="comment",
  description='comment on a user',
  #guild_ids=[guildId, 962348084208234556],
  client_id=[clientId],
)

@discord.option("user", type=discord.SlashCommandOptionType.user) # type = str also works
@discord.option("comment", type=discord.SlashCommandOptionType.string) # type = str also works

async def comment_user(  ctx,
  user: str,
  comment: str,
                     ): 
    desiredRow = 0
    indexSheet = sheet["A1"].value
    for i in range (1,int(indexSheet)+ 1):
       locateSheet = "A" + str(i)

       if i >= indexSheet and user.name != sheet[locateSheet].value:
          sheet["A1"] = indexSheet + 1
          indexSheet = sheet["A1"].value
          sheet[locateSheet] = user.name
          workbook.save("UserCommentSheet.xlsx")
          desiredRow = i
          break
       if user.name == sheet[locateSheet].value:
          print(locateSheet, 'already holds the user:', user.name)
          desiredRow = i
          break
       if sheet[locateSheet].value == None and user.name != sheet[locateSheet].value:
          print(locateSheet, 'is the new piece for', user.name)
          sheet[locateSheet] = user.name
          desiredRow = i
          break

    sheet["D" + str(desiredRow)] = sheet["C" + str(desiredRow)].value
    sheet["C" + str(desiredRow)] =  sheet["B" + str(desiredRow)].value
    sheet["B" + str(desiredRow)] = comment
       
       
          
          

    
    workbook.save("UserCommentSheet.xlsx")

    workbook.save("UserCommentSheet.xlsx")
    frog = await bot.fetch_user(user.id)
    now = datetime.datetime.now()
    try:
      embed = discord.Embed(
          title=f'{user.name}\'s Profile:',
          color=discord.Colour.blurple(), # Pycord provides a class with default colors you can choose from
      )
      embed.add_field(name=":one: Newest", value=sheet["B" + str(desiredRow)].value, inline=False,)
      embed.add_field(name=":two:", value=sheet["C" + str(desiredRow)].value, inline=False,)
      embed.add_field(name=":three: Oldest", value=sheet["D" + str(desiredRow)].value, inline=False,)
      embed.set_thumbnail(url=user.avatar)
      embed.set_author(name = f'Comments are kept anonymous!', icon_url='https://i.imgur.com/0dzewbq.gif')
      embed.set_footer(text=f'Lanbot.py only saves the latest 3 comments • Today at {now.strftime("%H:%M")}')

      await frog.send("A user has commented on your profile!",embed = embed)
      print(f'{ctx.user} has commented, \"{comment}\" on {user.name}\'s profile')
      await ctx.respond(f'Comment added for <@{user.id}>', ephemeral = True)
    except:
      print('Error informing user about comment.')
      await ctx.respond(f'There was an error commenting on <@{user.id}>\'s profile', ephemeral = True)
    


@bot.slash_command(
  name="viewcomments",
  description='View the comments on a user',
  #guild_ids=[guildId, 962348084208234556],
  client_id=[clientId],
)

@discord.option("user", type=discord.SlashCommandOptionType.user) # type = str also works

async def comment_embed(  ctx,
    user: str,
                     ): 
    indexSheet = sheet["A1"].value
    desiredRow = 0
    found = False
    now = datetime.datetime.now()
    for i in range (1,int(indexSheet)+ 1):
       locateSheet = "A" + str(i)
       if user.name == sheet[locateSheet].value:
          print(user.name, 'is in', locateSheet)
          desiredRow = i
          found = True
          break
    if not found:
       await ctx.respond(f'<@{user.id}> has no comments.', ephemeral = True)
    else:
      embed = discord.Embed(
          title=f'{user.name}\'s Profile:',
          color=discord.Colour.blurple(), # Pycord provides a class with default colors you can choose from
      )
      embed.add_field(name=":one: Newest", value=sheet["B" + str(desiredRow)].value, inline=False,)
      embed.add_field(name=":two:", value=sheet["C" + str(desiredRow)].value, inline=False,)
      embed.add_field(name=":three: Oldest", value=sheet["D" + str(desiredRow)].value, inline=False,)
      embed.set_thumbnail(url=user.avatar)
      embed.set_author(name = f'Lanbot.py Profile Pages', icon_url='https://i.imgur.com/0dzewbq.gif')
      embed.set_footer(text=f'Lanbot.py only saves the latest 3 comments • Today at {now.strftime("%H:%M")}')
      
      try:
        await ctx.respond(f'There\'s <@{user.id}>\'s profile', ephemeral = True)
        await ctx.send(embed = embed)
        print(f'{ctx.user} pulled up {user.name}\'s comment page.')
      except:
         await ctx.respond(f'There was an error fetching <@{user.id}>\'s profile', ephemeral = True)


  



@bot.event
async def on_ready():
    print(f'{bot.user} has connected to Discord!')
    await bot.change_presence(activity=discord.Activity(type=discord.ActivityType.watching, name="bleach"),status=discord.Status.idle)

bot.run(TOKEN)