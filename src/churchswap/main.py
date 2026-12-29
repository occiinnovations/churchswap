import os
from dotenv import load_dotenv
from fastapi import FastAPI, BackgroundTasks
import uvicorn
from .CS_controls import CHURCHSWAP_CONTROLS

load_dotenv()

app = FastAPI()

API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", 8001))


@app.post("/off")
async def shutdown(background_tasks: BackgroundTasks):
    import sys
    background_tasks.add_task(sys.exit, 0)
    return "ok"


@app.post("/command/{command}")
async def handle_command(command: str):
    command = command.lower()
    if command not in CHURCHSWAP_CONTROLS:
        return "Unknown command"

    action = CHURCHSWAP_CONTROLS[command][0]
    result = action()
    return result if result else "Success"


if __name__ == "__main__":
    uvicorn.run(app, host=API_HOST, port=API_PORT)
