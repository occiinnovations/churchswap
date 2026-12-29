from dotenv import load_dotenv
import os
import requests

load_dotenv()

API_PORT = os.getenv("API_PORT", "8001")
SERVER_URL = f"http://localhost:{API_PORT}"

while True:
    cmd = input("Enter command (on, off, detect, nodetect, or exit): ")
    if cmd.lower() == 'exit':
        break

    response = requests.post(f"{SERVER_URL}/command/{cmd}")
    print(response.text)
