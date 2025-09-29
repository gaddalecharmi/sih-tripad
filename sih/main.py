import asyncio

from dotenv import load_dotenv

from livekit.agents import AutoSubscribe, JobContext, WorkerOptions, cli, llm
from livekit.agents.voice import Agent
from livekit.plugins import openai, silero

load_dotenv()


async def entrypoint(ctx: JobContext):
    """
    Main entry point for the voice assistant agent.
    """
    initial_ctx = llm.ChatContext().append(
        role="system",
        text="You are OG alias Ojas Gambheera, a helpful voice assistant.",
    )

    await ctx.connect(auto_subscribe=AutoSubscribe.AUDIO_ONLY)
    print("Agent connected to the room.")

    assistant = Agent(
        instructions="You are OG alias Ojas Gambheera, a helpful voice assistant.",
        vad=silero.VAD(),
        stt=openai.STT(),
        llm=openai.LLM(),
        tts=openai.TTS(),
        chat_ctx=initial_ctx,
    )

    assistant.start(ctx.room)
    print("Voice assistant has started.")


if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))