import telebot
import datetime

# -----------------------------
# Bot Configuration
# -----------------------------
BOT_TOKEN = '8347862417:AAGbWi21Y9JkwmfU33FBpxhX0k7Vj2NnGYA''  # Apna bot token yaha daale
ADMIN_ID = 6764548697               # Apka Telegram ID jisko approve rights chahiye

# Private channel links (do not share directly)
CHANNELS = {
    "Channel1": "https://t.me/+v6jBnxo-BZExOTRl",
    "Channel2": "https://t.me/+E34P9Xf4YINhYmY1",
"channel3": "https://t.me/+R-zr9P3jAaswZjk1", }

# Bot instance
bot = telebot.TeleBot(BOT_TOKEN)

# -----------------------------
# Auto Logging Function
# -----------------------------
def log_request(user_id, username, channel_name):
    with open("bot_log.txt", "a") as f:
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"[{now}] User: {username} ({user_id}) requested {channel_name}\n")

# -----------------------------
# Start Command
# -----------------------------
@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "Welcome! Use /request <channel_name> to request access to a private channel.\n"
        "Available channels: " + ", ".join(CHANNELS.keys())
    )

# -----------------------------
# Request Command
# -----------------------------
@bot.message_handler(commands=['request'])
def request_channel(message):
    try:
        args = message.text.split()
        if len(args) != 2:
            bot.reply_to(message, "Usage: /request <channel_name>")
            return

        channel_name = args[1]
        if channel_name not in CHANNELS:
            bot.reply_to(message, "Invalid channel name!")
            return

        # Log request
        log_request(message.from_user.id, message.from_user.username, channel_name)

        # Notify admin
        bot.send_message(
            ADMIN_ID,
            f"User @{message.from_user.username} ({message.from_user.id}) requested {channel_name}.\n"
            f"Reply with /approve {message.from_user.id} {channel_name} to approve."
        )
        bot.reply_to(message, "Your request has been sent to the admin. Please wait for approval.")

    except Exception as e:
        bot.reply_to(message, f"Error: {e}")

# -----------------------------
# Approve Command (Admin Only)
# -----------------------------
@bot.message_handler(commands=['approve'])
def approve_channel(message):
    try:
        if message.from_user.id != ADMIN_ID:
            bot.reply_to(message, "You are not authorized!")
            return

        args = message.text.split()
        if len(args) != 3:
            bot.reply_to(message, "Usage: /approve <user_id> <channel_name>")
            return

        user_id = int(args[1])
        channel_name = args[2]

        if channel_name not in CHANNELS:
            bot.reply_to(message, "Invalid channel name!")
            return

        # Send channel link to user
        bot.send_message(user_id, f"Access approved! Here is your channel link: {CHANNELS[channel_name]}")
        bot.reply_to(message, f"User {user_id} has been approved for {channel_name}.")

    except Exception as e:
        bot.reply_to(message, f"Error: {e}")

# -----------------------------
# Run Bot
# -----------------------------
print("Bot is running...")
bot.infinity_polling()
