from __future__ import annotations

from calendar import c
import random
import asyncio
from struct import pack
from traceback import print_tb
from dotenv import load_dotenv
from livekit import agents

load_dotenv(".env")

responses = [
    "Lorem ipsum dolor sit amet",
    "Consectetur adipiscing elit",
    "Sed do eiusmod tempor incididunt",
    "Ut enim ad minim veniam",
    "Duis aute irure dolor in reprehenderit"
]


count = 5
async def entrpoint(ctx: agents.JobContext):
    print("entered the entry point")
    await ctx.connect()
    room = ctx.room

    def on_message(packet):
        global count
        # print(packet)
        msg = packet.data.decode()
        print("I got the message reply" , msg , packet)
        # print(packet.participant.identity , room.local_participant.identity)
        if count <= 0:
            return
        count -= 1
        # return
        if hasattr(packet, 'participant'):
            if packet.participant == room.local_participant.identity:
                return
        
        async def handle_message():
            reply = random.choice(responses)
            await room.local_participant.publish_data(reply.encode(), reliable=True)
        
        asyncio.create_task(handle_message())
    
    room.on("data_received", on_message)


if __name__ == "__main__":
    agents.cli.run_app(
        agents.WorkerOptions(
            entrypoint_fnc=entrpoint,
            agent_name="voice-agent"
        )
    )