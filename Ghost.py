here#!/usr/bin/env python3
"""
GHOST DISCORD - Termux Discord Multi-Tool
3D Model Spammer with Multi-Account Support
"""

import os
import sys
import json
import time
import requests
import threading
import itertools
import random
from concurrent.futures import ThreadPoolExecutor
from colorama import init, Fore, Style, Back

# Initialize colorama
init(autoreset=True)

class GhostDiscordSpammer:
    def __init__(self):
        self.config_file = "ghost_discord_config.json"
        self.config = self.load_config()
        self.accounts = []
        self.messages = []
        self.mention_ids = []
        
    def load_config(self):
        """Load configuration from file"""
        if os.path.exists(self.config_file):
            with open(self.config_file, 'r') as f:
                return json.load(f)
        return {
            "saved_tokens": [],
            "saved_channel_ids": [],
            "saved_guild_ids": [],
            "saved_messages": [],
            "saved_mention_ids": [],
            "default_settings": {
                "auto_save_token": True,
                "auto_save_channel": True,
                "auto_save_messages": True,
                "delay_between_messages": 0.01,
                "max_threads": 20,
                "spam_mode": "cycle",
                "auto_add_mentions": True
            }
        }
    
    def save_config(self):
        """Save configuration to file"""
        with open(self.config_file, 'w') as f:
            json.dump(self.config, f, indent=4)
    
    def print_banner(self):
        """Print 3D GHOST banner for Discord"""
        os.system('clear' if os.name == 'posix' else 'cls')
        
        banner = f"""
{Fore.WHITE}{Back.BLACK}
    ╔══════════════════════════════════════════════════════╗
    ║                                                      ║
    ║  ██████╗ ██╗  ██╗ ██████╗ ███████╗████████╗████████╗║
    ║ ██╔════╝ ██║  ██║██╔═══██╗██╔════╝╚══██╔══╝╚══██╔══╝║
    ║ ██║  ███╗███████║██║   ██║███████╗   ██║      ██║   ║
    ║ ██║   ██║██╔══██║██║   ██║╚════██║   ██║      ██║   ║
    ║ ╚██████╔╝██║  ██║╚██████╔╝███████║   ██║      ██║   ║
    ║  ╚═════╝ ╚═╝  ╚═╝ ╚═════╝ ╚══════╝   ╚═╝      ╚═╝   ║
    ║                                                      ║
    ║    [ DISCORD SUPER SPAMMER - ULTRA ADVANCED ]        ║
    ║                                                      ║
    ╚══════════════════════════════════════════════════════╝
{Style.RESET_ALL}
        """
        print(banner)
        print(f"{Fore.CYAN}════════════════════════════════════════════════════════")
        print(f"{Fore.GREEN}Version: 4.0 | Developer: GHOST Team")
        print(f"{Fore.YELLOW}Spammer + Name Changer + Mention System")
        print(f"{Fore.CYAN}════════════════════════════════════════════════════════\n")
    
    def print_menu(self):
        """Print main menu"""
        menu = f"""
{Fore.MAGENTA}[ GHOST DISCORD SUPER TOOL ]{Style.RESET_ALL}

{Fore.CYAN}[1]{Style.RESET_ALL} Single Account Spammer
{Fore.CYAN}[2]{Style.RESET_ALL} Multi-Account Spammer
{Fore.CYAN}[3]{Style.RESET_ALL} Smart Mention Spammer
{Fore.CYAN}[4]{Style.RESET_ALL} Change Server/Channel Name
{Fore.CYAN}[5]{Style.RESET_ALL} Spam + Change Name Simultaneously
{Fore.CYAN}[6]{Style.RESET_ALL} All-In-One Attack Mode
{Fore.CYAN}[7]{Style.RESET_ALL} Configure Messages & Mentions
{Fore.CYAN}[8]{Style.RESET_ALL} Manage Saved Data
{Fore.CYAN}[9]{Style.RESET_ALL} Settings & Speed Control
{Fore.CYAN}[10]{Style.RESET_ALL} Clear Screen
{Fore.RED}[0]{Style.RESET_ALL} Exit

{Fore.YELLOW}Select option: {Style.RESET_ALL}"""
        print(menu)
    
    def get_input(self, prompt, color=Fore.GREEN):
        """Get user input with colored prompt"""
        return input(f"{color}{prompt}{Style.RESET_ALL}")
    
    def send_discord_message(self, token, channel_id, message):
        """Send message to Discord channel"""
        try:
            url = f"https://discord.com/api/v9/channels/{channel_id}/messages"
            headers = {
                "Authorization": token,
                "Content-Type": "application/json",
                "User-Agent": "Mozilla/5.0"
            }
            data = {"content": message}
            response = requests.post(url, headers=headers, json=data, timeout=5)
            return response.status_code
        except Exception as e:
            return f"Error: {str(e)}"
    
    def change_channel_name(self, token, channel_id, new_name):
        """Change Discord channel name"""
        try:
            url = f"https://discord.com/api/v9/channels/{channel_id}"
            headers = {
                "Authorization": token,
                "Content-Type": "application/json"
            }
            data = {"name": new_name}
            response = requests.patch(url, headers=headers, json=data, timeout=5)
            return response.status_code
        except Exception as e:
            return f"Error: {str(e)}"
    
    def change_guild_name(self, token, guild_id, new_name):
        """Change Discord server (guild) name"""
        try:
            url = f"https://discord.com/api/v9/guilds/{guild_id}"
            headers = {
                "Authorization": token,
                "Content-Type": "application/json"
            }
            data = {"name": new_name}
            response = requests.patch(url, headers=headers, json=data, timeout=5)
            return response.status_code
        except Exception as e:
            return f"Error: {str(e)}"
    
    def test_token(self, token):
        """Test if Discord token is valid"""
        try:
            url = "https://discord.com/api/v9/users/@me"
            headers = {"Authorization": token}
            response = requests.get(url, headers=headers, timeout=5)
            if response.status_code == 200:
                user_data = response.json()
                return True, user_data.get('username', 'Unknown')
            return False, "Invalid token"
        except:
            return False, "Connection failed"
    
    def get_mention_ids(self):
        """Get user IDs for mentions"""
        print(f"\n{Fore.YELLOW}Enter user IDs to mention (type 'done' when finished):{Style.RESET_ALL}")
        print(f"{Fore.CYAN}Format: 123456789012345678 (18-digit Discord ID){Style.RESET_ALL}")
        
        self.mention_ids = []
        while True:
            user_id = self.get_input(f"Mention ID {len(self.mention_ids)+1}: ", Fore.CYAN)
            if user_id.lower() == 'done':
                if self.mention_ids:
                    break
                else:
                    print(f"{Fore.YELLOW}Add at least one ID or type 'skip' to continue without mentions{Style.RESET_ALL}")
                    continue
            
            if user_id.lower() == 'skip':
                self.mention_ids = []
                print(f"{Fore.YELLOW}Skipping mentions{Style.RESET_ALL}")
                break
            
            # Validate ID format (Discord IDs are usually 17-19 digits)
            if user_id.isdigit() and len(user_id) >= 17 and len(user_id) <= 20:
                self.mention_ids.append(user_id)
                print(f"{Fore.GREEN}✓ Added ID: {user_id}{Style.RESET_ALL}")
            else:
                print(f"{Fore.RED}✗ Invalid ID format. Should be 17-20 digits.{Style.RESET_ALL}")
        
        return self.mention_ids
    
    def add_mentions_to_message(self, message):
        """Add mentions to end of message"""
        if not self.mention_ids:
            return message
        
        mentions = " ".join([f"<@{user_id}>" for user_id in self.mention_ids])
        return f"{message}\n{mentions}"
    
    def single_spammer(self):
        """Single account spammer mode"""
        print(f"\n{Fore.BLUE}[ SINGLE ACCOUNT SPAMMER ]{Style.RESET_ALL}\n")
        
        # Get token
        token = self.get_input("Enter Discord token: ")
        save_token = self.get_input("Save token? (y/n): ").lower()
        if save_token == 'y':
            if token not in self.config["saved_tokens"]:
                self.config["saved_tokens"].append(token)
                self.save_config()
                print(f"{Fore.GREEN}✓ Token saved!{Style.RESET_ALL}")
        
        # Get channel ID
        channel_id = self.get_input("Enter channel ID: ")
        save_channel = self.get_input("Save channel ID? (y/n): ").lower()
        if save_channel == 'y':
            if channel_id not in self.config["saved_channel_ids"]:
                self.config["saved_channel_ids"].append(channel_id)
                self.save_config()
                print(f"{Fore.GREEN}✓ Channel ID saved!{Style.RESET_ALL}")
        
        # Get mention IDs
        self.get_mention_ids()
        
        # Use saved messages or create new
        if self.config["saved_messages"]:
            use_saved = self.get_input(f"Use saved messages? (y/n) [{len(self.config['saved_messages'])} saved]: ").lower()
            if use_saved == 'y':
                self.messages = self.config["saved_messages"]
                print(f"{Fore.GREEN}Loaded {len(self.messages)} saved messages{Style.RESET_ALL}")
            else:
                self.configure_messages_menu()
        else:
            self.configure_messages_menu()
        
        if not self.messages:
            print(f"{Fore.RED}✗ No messages configured!{Style.RESET_ALL}")
            return
        
        # Get spam settings
        try:
            delay = float(self.get_input(f"Delay between messages (default {self.config['default_settings']['delay_between_messages']}s): ") or 
                         str(self.config['default_settings']['delay_between_messages']))
        except:
            delay = self.config['default_settings']['delay_between_messages']
        
        print(f"\n{Fore.YELLOW}Starting spammer with delay: {delay}s{Style.RESET_ALL}")
        if self.mention_ids:
            print(f"{Fore.CYAN}Mentioning {len(self.mention_ids)} users in every message{Style.RESET_ALL}")
        print(f"{Fore.RED}Press CTRL+C to stop{Style.RESET_ALL}")
        
        try:
            msg_counter = 0
            start_time = time.time()
            
            for msg in itertools.cycle(self.messages):
                # Add mentions to message
                final_message = self.add_mentions_to_message(msg)
                
                status = self.send_discord_message(token, channel_id, final_message)
                msg_counter += 1
                
                if status == 200:
                    print(f"{Fore.GREEN}[{msg_counter}] ✓ Sent{Style.RESET_ALL}")
                else:
                    print(f"{Fore.RED}[{msg_counter}] ✗ Failed (Code: {status}){Style.RESET_ALL}")
                
                time.sleep(delay)
                
        except KeyboardInterrupt:
            end_time = time.time()
            total_time = end_time - start_time
            speed = msg_counter / total_time if total_time > 0 else 0
            print(f"\n{Fore.YELLOW}Spammer stopped!{Style.RESET_ALL}")
            print(f"{Fore.CYAN}Stats:{Style.RESET_ALL}")
            print(f"  Messages sent: {msg_counter}")
            print(f"  Total time: {total_time:.2f}s")
            print(f"  Speed: {speed:.2f} msg/s")
    
    def multi_account_spammer(self):
        """Multi-account spammer mode"""
        print(f"\n{Fore.BLUE}[ MULTI-ACCOUNT SPAMMER ]{Style.RESET_ALL}\n")
        
        # Get number of accounts
        try:
            num_accounts = int(self.get_input("Enter number of accounts to use: "))
        except ValueError:
            print(f"{Fore.RED}✗ Please enter a valid number!{Style.RESET_ALL}")
            return
        
        # Get mention IDs first (shared for all accounts)
        print(f"\n{Fore.YELLOW}Configure mentions (shared for all accounts):{Style.RESET_ALL}")
        self.get_mention_ids()
        
        # Get accounts data
        self.accounts = []
        for i in range(num_accounts):
            print(f"\n{Fore.CYAN}[ Account {i+1} ]{Style.RESET_ALL}")
            token = self.get_input(f"Enter token for account {i+1}: ")
            channel_id = self.get_input(f"Enter channel ID for account {i+1}: ")
            
            # Test token
            valid, username = self.test_token(token)
            if valid:
                print(f"{Fore.GREEN}✓ Valid token - User: {username}{Style.RESET_ALL}")
                save = self.get_input("Save this account? (y/n): ").lower()
                if save == 'y':
                    if token not in self.config["saved_tokens"]:
                        self.config["saved_tokens"].append(token)
                    if channel_id not in self.config["saved_channel_ids"]:
                        self.config["saved_channel_ids"].append(channel_id)
            else:
                print(f"{Fore.RED}✗ Invalid token{Style.RESET_ALL}")
                continue
            
            self.accounts.append({"token": token, "channel_id": channel_id})
        
        self.save_config()
        
        # Configure messages
        if self.config["saved_messages"]:
            use_saved = self.get_input(f"Use saved messages? (y/n) [{len(self.config['saved_messages'])} saved]: ").lower()
            if use_saved == 'y':
                self.messages = self.config["saved_messages"]
            else:
                self.configure_messages_menu()
        else:
            self.configure_messages_menu()
        
        if not self.messages:
            print(f"{Fore.RED}✗ No messages configured!{Style.RESET_ALL}")
            return
        
        # Get spam settings
        try:
            delay = float(self.get_input(f"Delay between messages per account (default {self.config['default_settings']['delay_between_messages']}s): ") or 
                         str(self.config['default_settings']['delay_between_messages']))
            max_threads = int(self.get_input(f"Max threads (default {self.config['default_settings']['max_threads']}): ") or 
                            str(self.config['default_settings']['max_threads']))
        except:
            delay = self.config['default_settings']['delay_between_messages']
            max_threads = self.config['default_settings']['max_threads']
        
        print(f"\n{Fore.YELLOW}Starting multi-account spammer...{Style.RESET_ALL}")
        print(f"{Fore.CYAN}Accounts: {len(self.accounts)} | Threads: {max_threads} | Delay: {delay}s{Style.RESET_ALL}")
        if self.mention_ids:
            print(f"{Fore.CYAN}Mentioning {len(self.mention_ids)} users in every message{Style.RESET_ALL}")
        print(f"{Fore.RED}Press CTRL+C to stop{Style.RESET_ALL}")
        
        try:
            msg_counter = [0] * len(self.accounts)
            start_time = time.time()
            running = True
            
            def spam_account(account_idx, account):
                nonlocal running
                token = account["token"]
                channel_id = account["channel_id"]
                local_counter = 0
                
                while running:
                    for msg in self.messages:
                        if not running:
                            break
                        
                        # Add mentions to message
                        final_message = self.add_mentions_to_message(msg)
                        
                        status = self.send_discord_message(token, channel_id, final_message)
                        msg_counter[account_idx] += 1
                        local_counter += 1
                        
                        if status == 200:
                            print(f"{Fore.GREEN}[A{account_idx+1}:{local_counter}] ✓ Sent{Style.RESET_ALL}")
                        else:
                            print(f"{Fore.RED}[A{account_idx+1}:{local_counter}] ✗ Failed (Code: {status}){Style.RESET_ALL}")
                        
                        time.sleep(delay)
            
            # Start threads
            threads = []
            for idx, account in enumerate(self.accounts):
                t = threading.Thread(target=spam_account, args=(idx, account))
                t.daemon = True
                t.start()
                threads.append(t)
                time.sleep(0.1)
            
            while running:
                time.sleep(0.1)
                
        except KeyboardInterrupt:
            running = False
            end_time = time.time()
            total_time = end_time - start_time
            total_messages = sum(msg_counter)
            speed = total_messages / total_time if total_time > 0 else 0
            
            print(f"\n{Fore.YELLOW}Multi-account spammer stopped!{Style.RESET_ALL}")
            print(f"{Fore.CYAN}Stats:{Style.RESET_ALL}")
            print(f"  Total accounts: {len(self.accounts)}")
            print(f"  Total messages: {total_messages}")
            print(f"  Total time: {total_time:.2f}s")
            print(f"  Speed: {speed:.2f} msg/s")
    
    def change_name_menu(self):
        """Change server or channel name"""
        print(f"\n{Fore.BLUE}[ CHANGE NAME ]{Style.RESET_ALL}\n")
        
        token = self.get_input("Enter Discord token: ")
        print(f"\n{Fore.YELLOW}What do you want to change?{Style.RESET_ALL}")
        print(f"{Fore.CYAN}[1]{Style.RESET_ALL} Server (Guild) Name")
        print(f"{Fore.CYAN}[2]{Style.RESET_ALL} Channel Name")
        print(f"{Fore.CYAN}[3]{Style.RESET_ALL} Both")
        
        choice = self.get_input("Select: ")
        
        new_server_name = ""
        new_channel_name = ""
        
        if choice in ["1", "3"]:
            guild_id = self.get_input("Enter server (guild) ID: ")
            new_server_name = self.get_input("Enter new server name: ")
        
        if choice in ["2", "3"]:
            channel_id = self.get_input("Enter channel ID: ")
            new_channel_name = self.get_input("Enter new channel name: ")
        
        print(f"\n{Fore.YELLOW}Changing names...{Style.RESET_ALL}")
        
        # Change server name
        if choice in ["1", "3"] and new_server_name:
            status = self.change_guild_name(token, guild_id, new_server_name)
            if status == 200:
                print(f"{Fore.GREEN}✓ Server name changed to: {new_server_name}{Style.RESET_ALL}")
            else:
                print(f"{Fore.RED}✗ Failed to change server name (Code: {status}){Style.RESET_ALL}")
        
        # Change channel name
        if choice in ["2", "3"] and new_channel_name:
            status = self.change_channel_name(token, channel_id, new_channel_name)
            if status == 200:
                print(f"{Fore.GREEN}✓ Channel name changed to: {new_channel_name}{Style.RESET_ALL}")
            else:
                print(f"{Fore.RED}✗ Failed to change channel name (Code: {status}){Style.RESET_ALL}")
    
    def spam_and_change_name(self):
        """Spam messages and change names simultaneously"""
        print(f"\n{Fore.BLUE}[ SPAM + CHANGE NAME SIMULTANEOUSLY ]{Style.RESET_ALL}\n")
        
        # Get token
        token = self.get_input("Enter Discord token: ")
        
        # Get channel ID for spamming
        spam_channel_id = self.get_input("Enter channel ID for spamming: ")
        
        # Get channel/server ID for name change
        print(f"\n{Fore.YELLOW}Name Change Target:{Style.RESET_ALL}")
        print(f"{Fore.CYAN}[1]{Style.RESET_ALL} Same channel (spam and rename same channel)")
        print(f"{Fore.CYAN}[2]{Style.RESET_ALL} Different channel")
        print(f"{Fore.CYAN}[3]{Style.RESET_ALL} Server name")
        
        name_choice = self.get_input("Select: ")
        
        name_target_id = spam_channel_id
        name_target_type = "channel"
        
        if name_choice == "2":
            name_target_id = self.get_input("Enter channel ID to rename: ")
        elif name_choice == "3":
            name_target_id = self.get_input("Enter server (guild) ID to rename: ")
            name_target_type = "server"
        
        new_name = self.get_input("Enter new name: ")
        
        # Get mention IDs
        self.get_mention_ids()
        
        # Configure messages
        self.configure_messages_menu()
        
        if not self.messages:
            print(f"{Fore.RED}✗ No messages configured!{Style.RESET_ALL}")
            return
        
        # Get settings
        try:
            delay = float(self.get_input(f"Delay between messages (default {self.config['default_settings']['delay_between_messages']}s): ") or 
                         str(self.config['default_settings']['delay_between_messages']))
        except:
            delay = self.config['default_settings']['delay_between_messages']
        
        print(f"\n{Fore.YELLOW}Starting simultaneous attack...{Style.RESET_ALL}")
        print(f"{Fore.CYAN}Spamming channel: {spam_channel_id}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}Changing name of: {name_target_id}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}New name: {new_name}{Style.RESET_ALL}")
        if self.mention_ids:
            print(f"{Fore.CYAN}Mentioning {len(self.mention_ids)} users{Style.RESET_ALL}")
        print(f"{Fore.RED}Press CTRL+C to stop{Style.RESET_ALL}")
        
        try:
            msg_counter = 0
            name_changed = False
            start_time = time.time()
            
            for msg in itertools.cycle(self.messages):
                # Add mentions to message
                final_message = self.add_mentions_to_message(msg)
                
                # Send message
                status = self.send_discord_message(token, spam_channel_id, final_message)
                msg_counter += 1
                
                if status == 200:
                    print(f"{Fore.GREEN}[{msg_counter}] ✓ Message sent{Style.RESET_ALL}")
                else:
                    print(f"{Fore.RED}[{msg_counter}] ✗ Message failed (Code: {status}){Style.RESET_ALL}")
                
                # Change name on first message
                if not name_changed:
                    if name_target_type == "channel":
                        name_status = self.change_channel_name(token, name_target_id, new_name)
                    else:
                        name_status = self.change_guild_name(token, name_target_id, new_name)
                    
                    if name_status == 200:
                        print(f"{Fore.GREEN}✓ Name changed to: {new_name}{Style.RESET_ALL}")
                        name_changed = True
                    else:
                        print(f"{Fore.RED}✗ Name change failed (Code: {name_status}){Style.RESET_ALL}")
                
                time.sleep(delay)
                
        except KeyboardInterrupt:
            end_time = time.time()
            total_time = end_time - start_time
            speed = msg_counter / total_time if total_time > 0 else 0
            print(f"\n{Fore.YELLOW}Attack stopped!{Style.RESET_ALL}")
            print(f"{Fore.CYAN}Stats:{Style.RESET_ALL}")
            print(f"  Messages sent: {msg_counter}")
            print(f"  Name changed: {'Yes' if name_changed else 'No'}")
            print(f"  Total time: {total_time:.2f}s")
    
    def all_in_one_attack(self):
        """All-in-one attack mode"""
        print(f"\n{Fore.BLUE}[ ALL-IN-ONE ATTACK MODE ]{Style.RESET_ALL}\n")
        
        # Get number of accounts
        try:
            num_accounts = int(self.get_input("Enter number of accounts: "))
        except ValueError:
            print(f"{Fore.RED}✗ Please enter a valid number!{Style.RESET_ALL}")
            return
        
        # Get attack parameters
        print(f"\n{Fore.YELLOW}Attack Configuration:{Style.RESET_ALL}")
        spam_channel_id = self.get_input("Enter spam channel ID: ")
        name_target_id = self.get_input("Enter name change target ID (channel/guild): ")
        name_target_type = self.get_input("Target type (1=channel, 2=server): ")
        new_name = self.get_input("Enter new name: ")
        
        # Get mention IDs
        self.get_mention_ids()
        
        # Configure messages
        self.configure_messages_menu()
        
        if not self.messages:
            print(f"{Fore.RED}✗ No messages configured!{Style.RESET_ALL}")
            return
        
        # Get accounts
        self.accounts = []
        for i in range(num_accounts):
            print(f"\n{Fore.CYAN}[ Account {i+1} ]{Style.RESET_ALL}")
            token = self.get_input(f"Token for account {i+1}: ")
            self.accounts.append({
                "token": token,
                "spam_channel": spam_channel_id,
                "name_target": name_target_id,
                "name_type": "channel" if name_target_type == "1" else "server"
            })
        
        # Get settings
        try:
            delay = float(self.get_input(f"Delay between messages (default {self.config['default_settings']['delay_between_messages']}s): ") or 
                         str(self.config['default_settings']['delay_between_messages']))
        except:
            delay = self.config['default_settings']['delay_between_messages']
        
        print(f"\n{Fore.YELLOW}Starting all-in-one attack...{Style.RESET_ALL}")
        print(f"{Fore.CYAN}Accounts: {num_accounts} | Target: {name_target_id}{Style.RESET_ALL}")
        print(f"{Fore.RED}Press CTRL+C to stop{Style.RESET_ALL}")
        
        try:
            running = True
            start_time = time.time()
            stats = {"messages": 0, "names_changed": 0}
            
            def attack_account(account):
                nonlocal running, stats
                msg_counter = 0
                name_changed = False
                
                while running:
                    for msg in self.messages:
                        if not running:
                            break
                        
                        # Add mentions
                        final_message = self.add_mentions_to_message(msg)
                        
                        # Send message
                        status = self.send_discord_message(account["token"], account["spam_channel"], final_message)
                        stats["messages"] += 1
                        msg_counter += 1
                        
                        if status == 200:
                            print(f"{Fore.GREEN}[+] Message {msg_counter} sent{Style.RESET_ALL}")
                        else:
                            print(f"{Fore.RED}[-] Message failed (Code: {status}){Style.RESET_ALL}")
                        
                        # Change name once per account
                        if not name_changed:
                            if account["name_type"] == "channel":
                                name_status = self.change_channel_name(account["token"], account["name_target"], new_name)
                            else:
                                name_status = self.change_guild_name(account["token"], account["name_target"], new_name)
                            
                            if name_status == 200:
                                print(f"{Fore.GREEN}✓ Name changed by this account{Style.RESET_ALL}")
                                stats["names_changed"] += 1
                                name_changed = True
                        
                        time.sleep(delay)
            
            # Start attack threads
            threads = []
            for account in self.accounts:
                t = threading.Thread(target=attack_account, args=(account,))
                t.daemon = True
                t.start()
                threads.append(t)
                time.sleep(0.2)
            
            while running:
                time.sleep(0.1)
                
        except KeyboardInterrupt:
            running = False
            end_time = time.time()
            total_time = end_time - start_time
            
            print(f"\n{Fore.YELLOW}All-in-one attack stopped!{Style.RESET_ALL}")
            print(f"{Fore.CYAN}Final Stats:{Style.RESET_ALL}")
            print(f"  Total messages: {stats['messages']}")
            print(f"  Names changed: {stats['names_changed']}/{num_accounts}")
            print(f"  Total time: {total_time:.2f}s")
            print(f"  Speed: {stats['messages']/total_time:.1f} msg/s" if total_time > 0 else "")
    
    def configure_messages_menu(self):
        """Configure spam messages"""
        print(f"\n{Fore.BLUE}[ CONFIGURE MESSAGES ]{Style.RESET_ALL}\n")
        
        self.messages = []
        print(f"{Fore.YELLOW}Enter messages to spam (one per line, type 'done' when finished):{Style.RESET_ALL}")
        print(f"{Fore.CYAN}Tip: Use @user in message to be replaced with mentions{Style.RESET_ALL}")
        
        msg_count = 0
        while True:
            msg_count += 1
            message = self.get_input(f"Message {msg_count}: ", Fore.CYAN)
            if message.lower() == 'done':
                if msg_count > 1:
                    break
                else:
                    print(f"{Fore.RED}✗ You must enter at least one message!{Style.RESET_ALL}")
                    continue
            
            if message:
                self.messages.append(message)
                print(f"{Fore.GREEN}✓ Added message {msg_count}{Style.RESET_ALL}")
        
        print(f"\n{Fore.GREEN}✓ Added {len(self.messages)} messages{Style.RESET_ALL}")
        
        # Save messages
        save = self.get_input("Save these messages? (y/n): ").lower()
        if save == 'y':
            self.config["saved_messages"] = self.messages
            self.save_config()
            print(f"{Fore.GREEN}✓ Messages saved!{Style.RESET_ALL}")
    
    def run(self):
        """Main program loop"""
        while True:
            self.print_banner()
            self.print_menu()
            
            try:
                choice = self.get_input("", Fore.YELLOW)
                
                if choice == "1":
                    self.single_spammer()
                elif choice == "2":
                    self.multi_account_spammer()
                elif choice == "3":
                    self.multi_account_spammer()  # Uses same as option 2 with mentions
                elif choice == "4":
                    self.change_name_menu()
                elif choice == "5":
                    self.spam_and_change_name()
                elif choice == "6":
                    self.all_in_one_attack()
                elif choice == "7":
                    self.configure_messages_menu()
                elif choice == "8":
                    self.manage_data_menu()
                elif choice == "9":
                    self.settings_menu()
                elif choice == "10":
                    continue
                elif choice == "0":
                    print(f"\n{Fore.GREEN}Thank you for using GHOST Discord Tool!{Style.RESET_ALL}")
                    time.sleep(1)
                    break
                else:
                    print(f"{Fore.RED}Invalid option! Please try again.{Style.RESET_ALL}")
                
                input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
                
            except KeyboardInterrupt:
                print(f"\n{Fore.YELLOW}Operation cancelled{Style.RESET_ALL}")
                input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
            except Exception as e:
                print(f"\n{Fore.RED}Error: {e}{Style.RESET_ALL}")
                input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")

def main():
    """Main function"""
    try:
        # Check for required modules
        required_modules = ['requests', 'colorama']
        for module in required_modules:
            try:
                __import__(module)
            except ImportError:
                print(f"{Fore.RED}Missing module: {module}{Style.RESET_ALL}")
                print(f"Install it with: pip install {module}")
                return
        
        # Create tool instance and run
        tool = GhostDiscordSpammer()
        tool.run()
        
    except KeyboardInterrupt:
        print(f"\n\n{Fore.YELLOW}Program terminated by user.{Style.RESET_ALL}")
    except Exception as e:
        print(f"\n{Fore.RED}Error: {e}{Style.RESET_ALL}")

if __name__ == "__main__":
    main()
