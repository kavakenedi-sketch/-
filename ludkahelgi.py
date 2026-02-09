import logging
from datetime import datetime
from telegram import Update
from telegram.ext import (
    Application,
    MessageHandler,
    filters,
    ContextTypes,
    CallbackContext
)
from telegram.constants import DiceEmoji

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Конфигурация бота
BOT_TOKEN = "7974077666:AAGiJB0wU8pdENc7JkjlZIqcOdyc1Q7O10M"
JACKPOT_PRIZE = "🧸 Ваш выгрыш: МИШКА"
JACKPOT_COMBINATION = "7️⃣7️⃣7️⃣"

async def handle_dice_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обрабатывает слоты - ТОЛЬКО три семерки"""
    if not update.message or not update.message.dice:
        return
    
    dice = update.message.dice
    user = update.effective_user
    
    # Только слот-машина
    if dice.emoji != DiceEmoji.SLOT_MACHINE:
        return
    
    # Значения dice для трех семерок (настройте под свою версию Telegram)
    JACKPOT_VALUES = [64]  # Примерные значения
    
    # Если это три семерки
    if dice.value in JACKPOT_VALUES:
        win_message = (
            f"🎉 **ДЖЕКПОТ!** 🎉\n\n"
            f"🎰 {JACKPOT_COMBINATION}\n"
            f"🎁 {JACKPOT_PRIZE}!\n\n"
            f"👤 @{user.username or user.first_name}\n"
            f"📅 {datetime.now().strftime('%H:%M')}"
        )
        
        await update.message.reply_text(
            win_message,
            parse_mode='Markdown',
            reply_to_message_id=update.message.message_id
        )
        logger.info(f"JACKPOT! User {user.id} won with dice value {dice.value}")
    # В противном случае - МОЛЧИМ

async def handle_text_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Проверяет текстовые сообщения на наличие трех семерок"""
    if not update.message or not update.message.text:
        return
    
    text = update.message.text
    user = update.effective_user
    
    # Простая проверка на три семерки
    if "7️⃣7️⃣7️⃣" in text or "777" in text:
        win_message = (
            f"🎉 **ТРИ СЕМЕРКИ!** 🎉\n\n"
            f"🎁 {JACKPOT_PRIZE}!\n\n"
            f"👤 @{user.username or user.first_name}"
        )
        
        await update.message.reply_text(
            win_message,
            parse_mode='Markdown',
            reply_to_message_id=update.message.message_id
        )
        logger.info(f"User {user.id} mentioned three sevens")
    # В противном случае - МОЛЧИМ

def main():
    """Запуск бота"""
    application = Application.builder().token(BOT_TOKEN).build()
    
    # Обработчик для игры в слоты
    application.add_handler(MessageHandler(
        filters.Dice.ALL,
        handle_dice_message
    ))
    
    # Обработчик для текстовых сообщений
    application.add_handler(MessageHandler(
        filters.TEXT,
        handle_text_message
    ))
    
    print("🤫 Бот запущен и молчит...")
    print(f"🎰 Ответит ТОЛЬКО на: {JACKPOT_COMBINATION}")
    print(f"🎁 Приз: {JACKPOT_PRIZE}")
    
    application.run_polling()

if __name__ == '__main__':
    main()