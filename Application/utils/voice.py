import asyncio
import edge_tts
import os
import ctypes


VOICE = "en-IN-NeerjaNeural"


async def generate_audio(text, output_file):
    communicate = edge_tts.Communicate(
        text,
        VOICE
    )

    await communicate.save(
        output_file
    )


def speak(text):

    output_file = os.path.abspath("nova_voice.mp3")

    # Generate the English voice
    asyncio.run(
        generate_audio(
            text,
            output_file
        )
    )

    # Play MP3 directly using Windows
    winmm = ctypes.windll.winmm

    alias = "nova_audio"

    # Open the MP3
    open_command = (
        f'open "{output_file}" type mpegvideo alias {alias}'
    )

    winmm.mciSendStringW(
        open_command,
        None,
        0,
        None
    )

    # Play and wait until finished
    play_command = f'play {alias} wait'

    winmm.mciSendStringW(
        play_command,
        None,
        0,
        None
    )

    # Close the audio
    close_command = f'close {alias}'

    winmm.mciSendStringW(
        close_command,
        None,
        0,
        None
    )