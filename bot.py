
        await q.edit_message_text(f"Saldo Kamu: {saldo}p", reply_markup=menu())
        return
    await q.answer("Tombol tidak dikenal")

def main():
    print("Bot jalan...")
    init_db()
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("wd", wd))
    app.add_handler(CallbackQueryHandler(button))
    app.add_handler(MessageHandler(filters.ALL & ~filters.COMMAND, handle_all))
    print("Bot siap, polling...")
    app.run_polling()

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
