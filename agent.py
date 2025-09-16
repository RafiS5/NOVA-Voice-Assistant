# Import necessary libraries and modules
from dotenv import load_dotenv

from livekit import agents
from livekit.agents import AgentSession, Agent, RoomInputOptions
from livekit.plugins import (
    noise_cancellation,
)
from livekit.plugins import google
from prompts import AGENT_INSTRUCTION, SESSION_INSTRUCTION
from tools import get_weather, search_web, send_email

# Load environment variables from .env file (API keys, credentials)
load_dotenv()


class Assistant(Agent):
    """Main AI Assistant class that defines the agent's capabilities"""
    def __init__(self) -> None:
        super().__init__(
            # System instructions that define the AI's personality and behavior
            instructions=AGENT_INSTRUCTION,
            # Use Google's Realtime API for voice interaction
            llm=google.beta.realtime.RealtimeModel(
                voice="Charon",  # Voice model for text-to-speech
                temperature=0.7  # Controls randomness/creativity in responses
            ),
            # Available tools the AI can use to help users
            tools=[
                get_weather,    # Get weather information for cities
                search_web,     # Search the internet using DuckDuckGo
                send_email,     # Send emails via Gmail
            ],
    )


async def entrypoint(ctx: agents.JobContext):
    """Main entry point - sets up and starts the AI agent session"""
    
    # Create a new agent session
    session = AgentSession(
        
    )

    # Start the session with configuration
    await session.start(
        room=ctx.room,
        agent=Assistant(),  # Use our custom Assistant class
        room_input_options=RoomInputOptions(
            # For telephony applications, use `BVCTelephony` instead for best results
            video_enabled=True,  # Enable video capabilities
            noise_cancellation=noise_cancellation.BVC(),  # Reduce background noise
        ),
        
    )

    # Connect to the LiveKit room
    await ctx.connect()

    # Start the conversation with a greeting/session instruction
    await session.generate_reply(
        instructions=SESSION_INSTRUCTION,
    )


if __name__ == "__main__":
    # Run the agent when script is executed directly
    agents.cli.run_app(agents.WorkerOptions(entrypoint_fnc=entrypoint))