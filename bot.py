
import os
import logging
from collections import Counter
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

logging.basicConfig(level=logging.INFO)

results = []

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Bienvenue sur CrashEbeneBot 🚀\n\n"
        "Je peux analyser les multiplicateurs que tu m'envoies.\n\n"
        "Envoie : /analyse 1.20 2.50 1.05 4.00"
    )

async def analyse(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        values = [float(x.replace(",", ".")) for x in context.args]
        values = [x for x in values if x >= 1.0]

        if len(values) < 3:
            await update.message.reply_text(
                "Envoie au moins 3 multiplicateurs valides."
            )
            return

        average = sum(values) / len(values)
        low = sum(x < 2 for x in values)
        high = sum(x >= 2 for x in values)

        message = (
            "📊 ANALYSE CRASH\n\n"
            f"Résultats analysés : {len(values)}\n"
            f"Moyenne : {average:.2f}x\n"
            f"Résultats sous 2x : {low}\n"
            f"Résultats à partir de 2x : {high}\n\n"
            "⚠️ Cette analyse décrit uniquement les résultats passés. "
            "Elle ne prédit pas le prochain multiplicateur."
        )

        await update.message.reply_text(message)

    except ValueError:
        await update.message.reply_text(
            "Format incorrect. Exemple : /analyse 1.20 2.50 3.00"
        )

async def aide(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "/start - Démarrer\n"
        "/analyse - Analyser les multiplicateurs\n"
        "/aide - Afficher les commandes"
    )

def main():
    token = os.environ.get("BOT_TOKEN")
    if not token:
        raise RuntimeError("BOT_TOKEN manquant")

    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("analyse", analyse))
    app.add_handler(CommandHandler("aide", aide))
    app.run_polling()

if __name__ == "__main__":
    main()

