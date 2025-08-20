
import os
import logging
from telegram.ext import Application, CommandHandler, MessageHandler, filters
from src.bot.handlers import start, handle_image

# Enable logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)


def main() -> None:
    """Run the bot."""
    # Get the token from environment variables
    token = os.getenv("TELEGRAM_TOKEN")
    if not token:
        raise ValueError("Please set the TELEGRAM_TOKEN environment variable.")

    # Create the Application and pass it your bot's token.
    application = Application.builder().token(token).build()

    # on different commands - answer in Telegram
    application.add_handler(CommandHandler("start", start))

    # on non command i.e message - echo the message on Telegram
    application.add_handler(MessageHandler(filters.PHOTO, handle_image))

    # Run the bot until the user presses Ctrl-C
    application.run_polling()


if __name__ == "__main__":
    main()
