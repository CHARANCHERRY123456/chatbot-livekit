from fastapi import FastAPI
from livekit import api
from livekit.protocol import agent_dispatch as ad
from fastapi.middleware.cors import CORSMiddleware
import os
import aiohttp
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all origins (good for development)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



LIVEKIT_URL = os.getenv("LIVEKIT_URL", "https://first-app-vt9pvf0h.livekit.cloud")
LIVEKIT_API_KEY = os.getenv("LIVEKIT_API_KEY")
LIVEKIT_API_SECRET = os.getenv("LIVEKIT_API_SECRET")

if not LIVEKIT_API_KEY or not LIVEKIT_API_SECRET:
    raise ValueError("LIVEKIT_API_KEY and LIVEKIT_API_SECRET must be set in environment variables")

async def create_agent_dispatch(room_name: str):
    try:
        async with aiohttp.ClientSession() as session:
            lk_api = api.LiveKitAPI(LIVEKIT_URL, LIVEKIT_API_KEY, LIVEKIT_API_SECRET)
            await lk_api.agent_dispatch.create_dispatch(
                ad.CreateAgentDispatchRequest(room=room_name, agent_name="voice-agent")
            )
    except Exception:
        pass

@app.get("/")
def home():
    return {"message": "Backend running"}

@app.get("/get-token")
async def get_token(username: str = "charan"):
    # await create_agent_dispatch("voice-room")
    
    token = api.AccessToken(LIVEKIT_API_KEY, LIVEKIT_API_SECRET).with_identity(
        username
    ).with_grants(api.VideoGrants(room_join=True, room="voice-room"))
    
    return {"token": token.to_jwt()}