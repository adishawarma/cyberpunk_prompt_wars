#!/usr/bin/env python3
"""
PROMPT WARS - AI App Creation Arena & Prompt Sandbox
Launcher Script
"""

import os
import sys
import uvicorn
import webbrowser
import time

def print_banner():
    banner = """
  ===================================================================
    ____  ____  ____  __  ______  ______  _       ______   ____  _____
   / __ \/ __ \/ __ \/  |/  / __ \/_  __/ / |     / / __ \/ __ \/ ___/
  / /_/ / /_/ / /_/ / /|_/ / /_/ / / /   | | /| / / /_/ / /_/ /\__ \ 
 / ____/ _, _/ ____/ /  / / ____/ / /    | |/ |/ / __  / _, _/___/ / 
/_/   /_/ |_/_/   /_/  /_/_/     /_/     |__/|__/_/ /_/_/ |_/____/  
                                                                    
         AI App Creation Arena & Antigravity Prompt Sandbox
  ===================================================================
    * Server starting at: http://127.0.0.1:8000
    * Interactive Sandbox: http://127.0.0.1:8000/#arena
  ===================================================================
"""
    print(banner)

def main():
    print_banner()
    host = "127.0.0.1"
    port = 8000

    print(f"[+] Starting Prompt Wars web server on http://{host}:{port}...")
    
    # Run uvicorn server
    uvicorn.run("app.main:app", host=host, port=port, reload=True)

if __name__ == "__main__":
    main()
