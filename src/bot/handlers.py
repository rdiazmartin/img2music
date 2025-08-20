
import os
from telegram import Update
from telegram.ext import ContextTypes
from src.services.llm_service import get_music_description
from src.services.audiocraft_service import generate_music

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(
        chat_id=update.effective_chat.id,
        text="Welcome to the Image-to-Music Bot! Send me an image, and I'll generate music for you.",
    )

async def handle_image(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handles image messages from the user."""
    await context.bot.send_message(
        chat_id=update.effective_chat.id, text="Processing your image..."
    )

    try:
        # Get the file id of the image
        file_id = update.message.photo[-1].file_id
        new_file = await context.bot.get_file(file_id)

        # Download the image
        downloaded_file = await new_file.download_as_bytearray()
        image_bytes = bytes(downloaded_file)

        # Get music description
        await context.bot.send_message(
            chat_id=update.effective_chat.id, text="Generating music description..."
        )
        description = get_music_description(image_bytes)

        if "Error" in description:
            await context.bot.send_message(
                chat_id=update.effective_chat.id, text=f"Sorry, there was an error: {description}"
            )
            return

        await context.bot.send_message(
            chat_id=update.effective_chat.id, text=f"Music description: {description}"
        )

        # Generate music
        await context.bot.send_message(
            chat_id=update.effective_chat.id, text="Generating music... This may take a moment."
        )
        music_file_path = generate_music(description)

        if music_file_path and os.path.exists(music_file_path):
            with open(music_file_path, "rb") as audio_file:
                await context.bot.send_audio(
                    chat_id=update.effective_chat.id, audio=audio_file
                )
            os.remove(music_file_path)  # Clean up the generated file
        else:
            await context.bot.send_message(
                chat_id=update.effective_chat.id, text="Could not generate the music file."
            )

    except Exception as e:
        print(f"An error occurred in handle_image: {e}")
        await context.bot.send_message(
            chat_id=update.effective_chat.id,
            text="An unexpected error occurred. Please try again later.",
        )
