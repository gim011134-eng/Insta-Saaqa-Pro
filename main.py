import os
import time
import random
from instagrapi import Client

# --- InstaGrowth-Pro-2026 ---
# Created by: The Sultan Amer

def start_bot():
    username = input("Enter Instagram Username: ")
    password = input("Enter Instagram Password: ")
    target = input("Enter Target Account (e.g. kyliejenner): ")

    cl = Client()

    try:
        print(f"\n[+] Logging in as {username}...")
        cl.login(username, password)
        print("[+] Login Successful! 🚀")

        print(f"[+] Fetching followers from {target}...")
        user_id = cl.user_id_from_username(target)
        followers = cl.user_followers(user_id, amount=100)

        print(f"[+] Found {len(followers)} real followers. Starting automation...")

        for user_id, info in followers.items():
            try:
                cl.user_follow(user_id)
                print(f"[✔] Followed: {info.username}")
                
                # Delay to prevent ban
                delay = random.randint(60, 120)
                print(f"[*] Sleeping for {delay} seconds...")
                time.sleep(delay)
            except Exception as e:
                print(f"[!] Error following {info.username}: {e}")
                continue

    except Exception as e:
        print(f"[-] Login Failed: {e}")

if __name__ == "__main__":
    print("--- Welcome to Amer's SAAQA Tool ---")
    start_bot()
      
