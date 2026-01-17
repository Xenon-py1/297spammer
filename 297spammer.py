import requests
import os
import time
import sys
from colorama import Fore, Style, init

# تهيئة الألوان لتعمل على كل الأنظمة
init(autoreset=True)

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    clear()
    # الشعار الذي طلبته بالضبط مع تنسيق الألوان
    banner = f"""
     ██████  █████╗███████╗
    ╚════██╗██╔══██╗╚══███╔╝
     █████╔╝╚██████║  ███╔╝ 
    ██╔═══╝  ╚═══██║ ███╔╝  
    ███████╗ █████╔╝███╔╝   
    ╚══════╝ ╚════╝ ╚══╝ ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
{Fore.YELLOW}       MADE BY 901 | 297
{Fore.MAGENTA} ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    """
    print(banner)

print_banner()

# المدخلات الأساسية
TOKEN = input(f"{Fore.GREEN}[?] {Fore.WHITE}Set your token: {Fore.CYAN}")
CHANNEL_ID = input(f"{Fore.GREEN}[?] {Fore.WHITE}Set target channel id: {Fore.CYAN}")
TARGET_USER_ID = input(f"{Fore.GREEN}[?] {Fore.WHITE}Set target user id: {Fore.CYAN}")
DELAY = 0.4 # السرعة المطلوبة

headers = {'Authorization': TOKEN}
url = f"https://discord.com/api/v9/channels/{CHANNEL_ID}/messages"

while True:
    messages_list = []
    print_banner()
    print(f"{Fore.YELLOW}[!] Enter your messages. Type {Fore.RED}'Done'{Fore.YELLOW} to start.")
    print(f"{Fore.MAGENTA}-----------------------------------------")

    # حلقة جمع الرسائل اللانهائية حتى كتابة Done
    while True:
        msg_input = input(f"{Fore.WHITE}[Msg {len(messages_list) + 1}]: {Fore.CYAN}")
        if msg_input.lower() == 'done':
            if len(messages_list) == 0:
                print(f"{Fore.RED}[-] Enter at least one message!")
                continue
            break
        messages_list.append(f"<@{TARGET_USER_ID}> {msg_input}")

    print(f"\n{Fore.GREEN}[+] Target Locked: {TARGET_USER_ID}")
    print(f"{Fore.RED}[!] Spamming... Press 'Ctrl + C' to stop.")
    
    sent_count = 0
    try:
        while True:
            for final_msg in messages_list:
                payload = {'content': final_msg}
                r = requests.post(url, headers=headers, json=payload)

                if r.status_code == 200 or r.status_code == 204:
                    sent_count += 1
                    print(f"{Fore.GREEN}[+] [{sent_count}] {Fore.WHITE}Sent! {Fore.YELLOW}[0.4s]", end='\r')
                elif r.status_code == 429:
                    retry_after = r.json().get('retry_after', 5)
                    print(f"\n{Fore.YELLOW}[-] Rate limited! Waiting {retry_after}s...")
                    time.sleep(retry_after)
                else:
                    print(f"\n{Fore.RED}[-] Error: {r.status_code}. Check Token/ID.")
                    break
                
                time.sleep(DELAY)
    except KeyboardInterrupt:
        print(f"\n\n{Fore.YELLOW}[!] Stopped! Messages sent this round: {sent_count}")
        action = input(f"{Fore.CYAN}[?] Type 'New' for new messages or 'Exit': ")
        if action.lower() == 'exit':
            print(f"{Fore.MAGENTA}Good Bye, Legend!")
            sys.exit()
        continue

