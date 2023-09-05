from telegram import Update
from telegram.ext import Updater, CommandHandler, CallbackContext
import psutil
import time

updater = Updater(token='', use_context=True)

def state(update: Update, context: CallbackContext) -> None:
    load_avg = psutil.getloadavg()[0]
    update.message.reply_text(f'Load average: {load_avg}')

def error(update: Update, context: CallbackContext) -> None:
    logger.warning('Update "%s" caused error "%s"', update, context.error)

def main() -> None:
    dispatcher = updater.dispatcher

    dispatcher.add_handler(CommandHandler("state", state))

    dispatcher.add_error_handler(error)

    updater.start_polling()

    while True:
        load_avg = psutil.getloadavg()[0]
        if load_avg > 27:
            updater.bot.send_message(chat_id='', text=f'High load average detected: {load_avg}')
        time.sleep(300)

    updater.idle()

if __name__ == '__main__':
    main()
