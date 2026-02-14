import discord
from discord.ext import commands
from discord import app_commands
from utils.osuapi import OsuApi
from utils.sheets import Sheet
from utils.conf import Conf

class Signup(commands.Cog):
    def __init__(self, bot):
        self.CONF = Conf()
        self.bot = bot
        self.api = OsuApi()
        self.sheets = Sheet()
        self.signups = True
        self.signup.description = f"Sign up to {self.CONF.tournament_name}."
        self.retract.description = f"Retract your signup from {self.CONF.tournament_name}."
        self.help.description = f"Show help information for the {self.CONF.tournament_name} commands."

    @commands.is_owner()
    @commands.command(name="togglesignups")
    async def togglesignups(self, ctx):
        self.signups = not self.signups
        status = "open" if self.signups else "closed"
        await ctx.send(f"Signups for {self.CONF.tournament_name} are now {status}.")

    @app_commands.command(name="signup")
    async def signup(self, interaction: discord.Interaction, osu_user_id: int):
        if not self.signups:
            await interaction.response.send_message(f"Signups for {self.tournament_name} are currently closed.", ephemeral=True)
            return
        
        await interaction.response.defer(ephemeral=True)
        user = interaction.user
        playerData = await self.api.get_player(osu_user_id)

        if playerData in [0, -1]:
            await interaction.followup.send("An error occurred while fetching your osu! profile. Please check your osu! ID or try again later.", ephemeral=True)
            return
            
        vals = self.sheets.read()

        if str(user.id) in vals:
            await interaction.followup.send(f"You have already signed up for {self.CONF.tournament_name} with the osu! user ID {vals[str(user.id)]}. If you wish to change your signup, please retract your current signup with /retract and then sign up again.", ephemeral=True)
            return
        
        vals[str(user.id)] = str(osu_user_id)
        self.sheets.update(vals)

        await self.modify_role(user.id, add=True)

        await interaction.followup.send(f"Signed up osu! user [{playerData['username']}](<https://osu.ppy.sh/users/{osu_user_id}>). View all signups [here](<{self.CONF.sheet_link}>). Retract your signup at any time with /retract", ephemeral=True)

    @app_commands.command(name="retract")
    async def retract(self, interaction: discord.Interaction):
        await interaction.response.defer(ephemeral=True)
        user = interaction.user
        vals = self.sheets.read()
        vals.pop(str(user.id), None)
        self.sheets.update(vals)

        await self.modify_role(user.id, add=False)

        await interaction.followup.send("Your signup has been retracted.", ephemeral=True)

    async def modify_role(self, user_id: int, add: bool = True):
        server = self.bot.get_guild(self.CONF.server_id)
        if server:
            member = server.get_member(user_id)
            if member:
                role = server.get_role(self.CONF.player_role_id)
                if role:
                    if add:
                        await member.add_roles(role)
                    else:
                        await member.remove_roles(role)

    @app_commands.command(name="help")
    async def help(self, interaction: discord.Interaction):
        help_message = (
            "/signup <osu_user_id> - Sign up and link your Discord and osu! ID.\n"
            "/retract - Retract your signup.\n"
            "/help - Show this help message.\n\n")
        await interaction.response.send_message(help_message, ephemeral=True)

async def setup(bot):
    await bot.add_cog(Signup(bot))