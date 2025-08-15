import random, discord, counter
from discord.ext import commands
from files import get_token, get_responses, get_servers


intents = discord.Intents.default()
intents.messages = True
intents.message_content = True
intents.guilds = True

bot = commands.Bot(command_prefix="!", intents=intents)

counter = counter.counter()
responses = get_responses()
servers = get_servers()


@bot.event
async def on_ready():
    print("starting bot")
    for guild in bot.guilds:
        print(guild.id)
        counter.add_server(str(guild.id)) # type: ignore
        if(guild.id in servers):
            for channel in guild.text_channels:
                async for message in channel.history(limit=None, oldest_first=True):
                    if not message.content.startswith("!"):
                        for word in counter.tracked_words: # type: ignore
                            if message.content.count(word)>0:
                                counter.add_count(str(guild.id), word, str(message.author.id), message.content.count(word)) # type: ignore
    print("done parsing")

@bot.event
async def on_message(message: discord.Message):
    if message.author!=bot.user:
        msg = message.content
        if not msg.startswith("!count"): 
            for word in counter.tracked_words: # type: ignore
                if msg.count(word)>0:
                    await message.channel.send(responses[random.randrange(0,len(responses))])
                    counter.add_count(str(message.guild.id), word, str(message.author.id), msg.count(word)) # type: ignore

    await bot.process_commands(message)

@bot.command()
async def count(ctx, member: discord.Member, *, word=None):
    id = str(member.id)
    server_id = str(ctx.guild.id)
    message = f"{member.mention}` "
    print(f"Fetching counts for {member.name}: {id}")
    if word == None:
        message += f"has said it {counter.get_total_count(server_id, id)} times" # type: ignore
    else:
        message += f"has said {word} {counter.get_count(server_id, word, id)} times" # type: ignore
    message +='`'
    await ctx.send(message)

if __name__ == '__main__':
    bot.run(get_token())