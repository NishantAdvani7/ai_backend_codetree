import sys
from pathlib import Path
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Add the parent directory (python_AI_and_backend_code) to sys.path
sys.path.append(str(Path(__file__).resolve().parent.parent))

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from AI.model import llmAnswer
import socketio
from fastapi.concurrency import run_in_threadpool


app = FastAPI()

sio = socketio.AsyncServer(
    async_mode="asgi",
    cors_allowed_origins="*"
)

socket_app = socketio.ASGIApp(
    sio,
    app
)


@sio.event
async def connect(sid, environ, auth):
    print("server is connected to socket:")


@sio.event
async def message(sid, data):
    try:
        question = data["question"]

        # llmAnswer is a blocking/sync call, so run it in a threadpool
        # to avoid blocking the event loop (and other connected clients).
        answer_llm = await run_in_threadpool(llmAnswer, question)

        await sio.emit(
            "message",
            {"answer": answer_llm},
            to=sid
        )

    except Exception as e:
        print("Error:", e)

        await sio.emit(
            "message",
            {"answer": "Something went wrong"},
            to=sid
        )


@sio.event
async def disconnect(sid):
    print("server is disconnected:")