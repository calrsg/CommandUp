import discord
from discord.ext import commands
import os
from utils.conf import Conf


class Core(commands.Bot):

    intents = discord.Intents.default()

    # Required intents
    intents.message_content = True  # Needed to read message content for link detection
    intents.guilds = True  # Needed for server stats and guild info
    intents.members = True
    
    # Disabled to avoid performance degredation in large servers
    intents.presences = False 
    intents.typing = False
    intents.voice_states = False
    intents.webhooks = False
    intents.integrations = False
    intents.invites = False 

    member_cache_flags = discord.MemberCacheFlags.from_intents(intents)

    def __init__(self):
        self.CONF = Conf()
        allowed_mentions = discord.AllowedMentions(everyone=False, roles=False, users=True)

        owners = [73389450113069056]
        super().__init__(command_prefix=self.CONF.discord_command_prefixes, case_insensitive=True,
                         intents=self.intents, owner_ids=set(owners), allowed_mentions=allowed_mentions, 
                         member_cache_flags=self.member_cache_flags, max_messages=1000)


    async def on_ready(self):
        print("Bot initialised.")
        await self.startup()

    async def startup(self):
        print("Attempting to load cogs...")
        for filename in os.listdir("cogs"):
            if filename.endswith(".py"):
                # loads filename, removes last 3 characters (because load works with filename itself, not extension)
                await self.load_extension(f"cogs.{filename[:-3]}")
                print(f"{filename} successfully loaded.")

        print("All cogs parsed.")

        await self.tree.sync()
        
        print("Bot is ready.")
        
    def run(self):
        super().run(self.CONF.discord_bot_token)

if __name__ == "__main__":
    core = Core()
    core.run()