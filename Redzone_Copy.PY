from os import system
import psutil
from pypresence import Presence
import time
import sys
import discord
import asyncio
import colorama
from colorama import Fore, init, Style
import platform

# แก้ไขปัญหาโมดูล cgi สำหรับ Python 3.13+
try:
    import cgi
except ImportError:
    try:
        import legacy_cgi as cgi
    except ImportError:
        pass

init(autoreset=True)
start_time = time.time()

# เเกะ BY kxun ||https://discord.gg/aCnuuhUu9k||
intents = discord.Intents.all()
client = discord.Client(intents=intents)

os_name = platform.system()
if os_name == 'Windows':
    system('cls')
else:
    system('clear')
    print(chr(27) + '[2J')

# --- หน้าตา UI เดิม ---
print(f'{Fore.RESET}\n\n\n         ██▀███   ▓█████▓█████▄ ▒███████▒ ▒█████   ███▄    █  ▓█████      ██████   ██░ ██  ▒█████   ██▓███  \n        ▓██ ▒ ██▒ ▓█   ▀▒██▀ ██▌▒ ▒ ▒ ▄▀░▒██▒  ██▒ ██ ▀█    █  ▓█   ▀    ▒██    ▒ ▒▓██░ ██ ▒██▒  ██▒▓██░  ██ \n        ▓██ ░▄█ ▒ ▒███  ░██   █▌░ ▒ ▄▀▒░ ▒██░  ██▒▓██  ▀█ ██▒ ▒███      ░ ▓██▄   ░▒██▀▀██ ▒██░  ██▒▓██░ ██▓▒\n        ▒██▀▀█▄   ▒▓█  ▄░▓█▄   ▌  ▄▀▒   ░▒██   ██░▓██▒  ▐▌██▒ ▒▓█  ▄      ▒   ██▒ ░▓█ ░██ ▒██   ██░▒██▄█▓▒ ▒\n        ░██▓ ▒██▒▒░▒████░▒████▓ ▒███████▒░ ████▓▒░▒██░   ▓██░▒░▒████    ▒██████▒▒ ░▓█▒░██▓░ ████▓▒░▒██▒ ░  ░\n        ░ ▒▓ ░▒▓░░░░ ▒░  ▒▒▓   ▒ ░▒▒ ▓░▒░▒░ ▒░▒░▒░ ░ ▒░   ▒ ▒ ░░░ ▒░     ▒ ▒▓▒ ▒ ░  ▒ ░░▒░▒░ ▒░▒░▒░ ▒▓▒░ ░  ░\n         ░▒ ░ ▒░░ ░ ░    ░ ▒   ▒  ░▒ ▒ ░ ▒  ░ ▒ ▒░ ░ ░░   ░ ▒░░ ░ ░      ░ ░▒  ░    ▒ ░▒░ ░  ░ ▒ ▒░ ░▒ ░      \n          ░   ░      ░    ░ ░   ░ ░ ░ ░ ░ ░░ ░ ░ ▒     ░   ░ ░     ░      ░  ░  ░    ░  ░░ ░░ ░ ░ ▒  ░░        \n          ░      ░   ░      ░      ░ ░        ░ ░           ░ ░   ░            ░    ░  ░  ░    ░ ░            \n\n                                                                         CRACK BY KXUN ||.discord.gg/aCnuuhUu9k||\n{Style.RESET_ALL}\n        ')

token = input(Fore.RESET + '\n   [#] Please Enter Your Token: ')
guild_s = input(Fore.RESET + '\n   [#] Please Enter Guild Id You Want To Copy: ')
guild = input(Fore.RESET + '\n   [#] Please Enter Guild Id Where You Want To Copy: ')

input_guild_id = guild_s
output_guild_id = guild

print('  ')
print('  ')

# --- ฟังก์ชันการแสดงผลเดิม ---
def print_add(message):
    print(f'{Fore.GREEN}[+] {Style.RESET_ALL} {message}')

def print_delete(message):
    print(f'{Fore.RED}[-] {Style.RESET_ALL} {message}')

def print_warning(message):
    print(f'{Fore.RED}[#] {Style.RESET_ALL} {message}')

def print_error(message):
    print(f'{Fore.RED}[!] {Style.RESET_ALL} {message}')

class Clone:
    @staticmethod
    async def roles_delete(guild_to: discord.Guild):
        for role in guild_to.roles:
            try:
                if role.name != '@everyone':
                    await role.delete()
                    print_delete(f'Deleting Role {Fore.RED}{role.name}')
            except discord.Forbidden:
                print_error(f'Error While Deleting Role {role.name}')
            except discord.HTTPException:
                print_error(f'Unable to Delete Role {role.name}')

    @staticmethod
    async def roles_create(guild_to: discord.Guild, guild_from: discord.Guild):
        roles = []
        for role in guild_from.roles:
            if role.name != '@everyone':
                roles.append(role)
        roles = roles[::-1]
        for role in roles:
            try:
                await guild_to.create_role(name=role.name, permissions=role.permissions, colour=role.colour, hoist=role.hoist, mentionable=role.mentionable)
                print_add(f'Created Role {Fore.GREEN}{role.name}')
            except discord.Forbidden:
                print_error(f'Error While Creating Role {role.name}')
            except discord.HTTPException:
                print_error(f'Unable to Create Role {role.name}')

    @staticmethod
    async def channels_delete(guild_to: discord.Guild):
        for channel in guild_to.channels:
            try:
                await channel.delete()
                print_delete(f'Deleting Channel {Fore.RED}{channel.name}')
            except discord.Forbidden:
                print_error(f'Error While Deleting Channel {channel.name}')
            except discord.HTTPException:
                print_error(f'Unable To Delete Channel {channel.name}')

    @staticmethod
    async def categories_create(guild_to: discord.Guild, guild_from: discord.Guild):
        for channel in guild_from.categories:
            try:
                overwrites_to = {}
                for key, value in channel.overwrites.items():
                    role = discord.utils.get(guild_to.roles, name=key.name)
                    if role:
                        overwrites_to[role] = value
                new_channel = await guild_to.create_category(name=channel.name, overwrites=overwrites_to)
                await new_channel.edit(position=channel.position)
                print_add(f'Created Category {Fore.GREEN}{channel.name}')
            except:
                print_error(f'Unable To Create Category {channel.name}')

    @staticmethod
    async def channels_create(guild_to: discord.Guild, guild_from: discord.Guild):
        for channel_text in guild_from.text_channels:
            try:
                category = discord.utils.get(guild_to.categories, name=channel_text.category.name) if channel_text.category else None
                overwrites_to = {}
                for key, value in channel_text.overwrites.items():
                    role = discord.utils.get(guild_to.roles, name=key.name)
                    if role:
                        overwrites_to[role] = value
                await guild_to.create_text_channel(name=channel_text.name, overwrites=overwrites_to, position=channel_text.position, topic=channel_text.topic, slowmode_delay=channel_text.slowmode_delay, nsfw=channel_text.nsfw, category=category)
                print_add(f'Created Text Channel {Fore.GREEN}{channel_text.name}')
            except:
                print_error(f'Error Creating Text Channel {channel_text.name}')

        for channel_voice in guild_from.voice_channels:
            try:
                category = discord.utils.get(guild_to.categories, name=channel_voice.category.name) if channel_voice.category else None
                overwrites_to = {}
                for key, value in channel_voice.overwrites.items():
                    role = discord.utils.get(guild_to.roles, name=key.name)
                    if role:
                        overwrites_to[role] = value
                await guild_to.create_voice_channel(name=channel_voice.name, overwrites=overwrites_to, position=channel_voice.position, bitrate=channel_voice.bitrate, user_limit=channel_voice.user_limit, category=category)
                print_add(f'Created Voice Channel {Fore.GREEN}{channel_voice.name}')
            except:
                print_error(f'Error Creating Voice Channel {channel_voice.name}')

    @staticmethod
    async def guild_edit(guild_to: discord.Guild, guild_from: discord.Guild):
        icon_image = None
        try:
            if guild_from.icon:
                icon_image = await guild_from.icon.read()
        except:
            print_error(f'Can\'t read icon image from {guild_from.name}')
        
        try:
            await guild_to.edit(name=guild_from.name, icon=icon_image)
            print_add(f'Guild Settings Updated: {Fore.GREEN}{guild_to.name}')
        except discord.Forbidden:
            print_error(f'Error While Changing Guild Settings: {guild_to.name}')

@client.event
async def on_ready():
    print(f'\n [#] Token Login : {client.user}')
    print(' [#] Start copying the server.')
    guild_from = client.get_guild(int(input_guild_id))
    guild_to = client.get_guild(int(output_guild_id))
    
    if guild_from and guild_to:
        await Clone.guild_edit(guild_to, guild_from)
        await Clone.roles_delete(guild_to)
        await Clone.channels_delete(guild_to)
        await Clone.roles_create(guild_to, guild_from)
        await Clone.categories_create(guild_to, guild_from)
        await Clone.channels_create(guild_to, guild_from)
        
        print(f'{Fore.GREEN}\n\n         [*] The copying of the server is complete.\n\n    {Style.RESET_ALL}')
    else:
        print_error("Cannot find one or both servers. Make sure the ID is correct.")
        
    await asyncio.sleep(5)
    await client.close()

try:
    client.run(token, bot=False)
except discord.LoginFailure:
    print_error("Invalid Token!")
except Exception as e:
    print_error(f"Error: {e}")