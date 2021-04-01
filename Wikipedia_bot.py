from telegram import ReplyKeyboardMarkup,InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import MessageHandler, CommandHandler, Updater, CallbackQueryHandler, Filters
import wikipedia
import sqlite3

buttons2 = ReplyKeyboardMarkup([['Statistics'],['Show users']],resize_keyboard=True)
l2 = []


l = []
i2_l = []
i_l = []




buttons_photo=[
    [
        InlineKeyboardButton('Jo\'natish',callback_data='ha1'),
        InlineKeyboardButton("Bekor qilish",callback_data='yo\'q')
    ]
]
buttons_video=[
    [
        InlineKeyboardButton('Jo\'natish',callback_data='ha2'),
        InlineKeyboardButton("Bekor qilish",callback_data='yo\'q')
    ]
]
buttons_audio=[
    [
        InlineKeyboardButton('Jo\'natish',callback_data='ha3'),
        InlineKeyboardButton("Bekor qilish",callback_data='yo\'q')
    ]
]
buttons_text=[
    [
        InlineKeyboardButton('Jo\'natish',callback_data='ha4'),
        InlineKeyboardButton("Bekor qilish",callback_data='yo\'q')
    ]
]



lan =''
def start(update,context):
    
    text = f'Salom,{update.message.from_user.name}, qaysi mavzuda maqola izlamoqdasiz ?.'
    
    update.message.reply_text(text)

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS users(
        FirstName text,
        Username text,
        user_id INTEGER
    )''')
    
    
    conn.commit()
    conn.close()

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    if cursor.execute(f"SELECT user_id FROM users WHERE user_id = ?", (update.message.from_user.id,)).fetchall() != []:
        pass
    elif cursor.execute(f"SELECT user_id FROM users WHERE user_id = ?", (update.message.from_user.id,)).fetchall() == []:
        cursor.execute("INSERT INTO users VALUES(?, ?, ?)", (update.message.from_user.first_name, update.message.from_user.name, update.message.from_user.id))
    conn.commit()
    conn.close()

msg = ''

def search(update,context):
    l5 =''
    global i2_l
    global msg
    msg = update.message.text
       
    if msg=='Statistics' and update.message.from_user.id==0:
        conn = sqlite3.connect('users.db')
        cur = conn.cursor()
        num = cur.execute("SELECT COUNT(*) FROM users")
        t = ["0\n", "0", "0", "0","0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"]
        for n in num:
            
            for i in n:
                msg5_text = f'📈Statistics:\n\nNumber of users - {i+len(t)}'
        conn.commit()
        conn.close()
        update.message.reply_text(msg5_text)
    
    elif msg == "Show users" and update.message.from_user.id == 0:
        
        conn = sqlite3.connect('users.db')
        cur = conn.cursor()
        num = cur.execute("SELECT COUNT(*) FROM users")
        purchases = [(update.message.from_user.name, update.message.from_user.id,update.message.from_user.first_name,),
                    ('-----','@removed_user','0',),
                    ('-----','-----','0',),
                    ('-----','-----','0',),
                    ('-----','-----','0',),
                    ('-----','-----','0',),
                    ('-----','-----','0',),
                    ('-----','-----','0',),
                    ('-----','-----','0',),
                    ('-----','-----','0',),
                    ('-----','-----','0',),
                    ('-----','-----','0',),
                    ('-----','-----','0',),
                    ('-----','-----','0',),
                    ('-----','-----','0',),
                    ('-----','-----','0',),
                    ('-----','-----','0',),
                    ('-----','-----','0',),
                    ('-----','-----','0',),
                    ('-----','-----','0',),
                    ('-----','-----','0',),
                    ('-----','-----','0',),
                    ('-----','-----','0',),
                    ('-----','-----','0',),
                    ('-----','-----','0',),
                    ('-----','-----','0',),
                    ('-----','-----','0',),
                    ('-----','-----','0',),
                    ('-----','-----','0',),
                    ('-----','-----','0',),
                    ('-----','-----','0',),
                    ('-----','-----','0',),
                    ('-----','-----','0',),
                    ]
        cur.executemany('INSERT INTO users VALUES (?,?,?)', purchases)
        for username,name,idd in cur.execute('SELECT * FROM users ORDER BY user_id'):
            if str(username).isnumeric():
                i2_l.append(username)
            elif str(name).isnumeric():
                i2_l.append(name)
            elif str(idd).isnumeric():
                i2_l.append(idd)
        for row in cur.execute('SELECT * FROM users ORDER BY user_id'):
            l5 += str(row) + '\n'
        
        try:
            update.message.reply_text(l5)
        except:
            a = l5
            b = len(a)//4096
            b2 = ''
            n = 1
            m = 4096
            for i in range(b):
                if n == 1:
                    b2 += a[:4096] + ' '
                else:
                    n2 = 4096*n
                    b2 += a[m:n2]
                m += 4096
                n += 1
                update.message.reply_text(b2)

    elif msg =='/developer':
        update.message.reply_text('👨‍💻: @bobur_khamzayev')
    elif msg =='Show users' and update.message.from_user.id == 0:
        try:
            update.message.reply_text(list(set(i_l)),reply_markup=buttons2)
        except:
            msg2 = list(set(i_l))
            a = len(msg2)//2
            update.message.reply_text(msg2[:a],reply_markup=buttons2)
            update.message.reply_text(msg2[a:],reply_markup=buttons2)
    elif  msg[:3]=='rbt' and update.message.from_user.id==0:
        global r_text
        r_text = msg[4:]
        update.message.reply_text(r_text,reply_markup=InlineKeyboardMarkup(buttons_text))

    else:
        try:
            wikipedia.set_lang('uz')
            maqola = wikipedia.page(str(msg))
            a = maqola.summary
            if len(a) >= 4096:
                b = len(a)//4096
                b2 = ''
                n = 1
                m = 4096
                for i in range(b):
                    if n == 1:
                        b2 += a[:4096] + ' '
                    else:
                        n2 = 4096*n
                        b2 += a[m:n2]
                    m += 4096
                    n += 1
                    update.message.reply_text(b2)

                    
                
            else:
                b = a
                b2 = ''
                update.message.reply_text(b)
            
        except:
            text2 =  'Kechirasiz, men ushbu mavzu bo\'yicha biron bir maqola topa olmayapman'
            update.message.reply_text(text2)



def set_language(update,context):
    
    query = update.callback_query
    

    
    query.message.delete()
    
   
    if query.data=='ha1':

        for i in i2_l:

            try:

                update.effective_user.id = i
                context.bot.send_photo(update.effective_user.id, photo=open('.jpg', 'rb'), caption=cr)

            except:
                update.effective_user.id=0
                context.bot.send_message(update.effective_user.id, text='ERROR')
    elif query.data=='yo\'q':
        context.bot.send_message(update.effective_user.id,text = '⬅️Back',reply_markup=buttons2)
    elif query.data=='ha2':

        for i in i2_l:

            try:

                update.effective_user.id = i
                context.bot.send_video(update.effective_user.id, video=open('.mp4', 'rb'), caption=cv)

            except:
                update.effective_user.id=0
                context.bot.send_message(update.effective_user.id, text='ERROR')
    elif query.data=='ha3':

        for i in i2_l:

            try:

                update.effective_user.id = i
                context.bot.send_audio(update.effective_user.id, audio=open('.mp3', 'rb'), caption=ca)

            except:
                update.effective_user.id=0
                context.bot.send_message(update.effective_user.id, text='ERROR')
    
    elif query.data=='ha4':
        
        for i in i2_l:

            try:

                update.effective_user.id = i
                context.bot.send_message(update.effective_user.id, text=r_text)

            except:
                update.effective_user.id=0
                context.bot.send_message(update.effective_user.id, text='ERROR')
    
    
    

def receive_photo(update,context):


    if update.message.from_user.id == 0 and update.message.caption[:3]=='rbr':
        msg = update.message.photo[-1].get_file()
        msg.download(".jpg")
        global cr
        cr = update.message.caption[4:]
        update.message.reply_photo(photo=open('.jpg','rb'),caption=cr,reply_markup=InlineKeyboardMarkup(buttons_photo))



    
    else:
        text2 =  'Kechirasiz, men ushbu mavzu bo\'yicha biron bir maqola topa olmayapman'
        update.message.reply_text(text2)
     


def receive_video(update,context):

    if update.message.from_user.id == 0 and update.message.caption[:3]=='rbv':
        msg = update.message.video.get_file()
        msg.download('.mp4')
        global cv
        cv = update.message.caption[4:]
        update.message.reply_video(video=open('.mp4','rb'),caption=cv,reply_markup=InlineKeyboardMarkup(buttons_video))


    
    else:
        text2 =  'Kechirasiz, men ushbu mavzu bo\'yicha biron bir maqola topa olmayapman'
        update.message.reply_text(text2)
     

def receive_audio(update,context):


    if update.message.from_user.id == 0 and update.message.caption[:3]=='rba':
        msg = update.message.audio.get_file()
        msg.download('.mp3')
        global ca
        ca = update.message.caption[4:]
        update.message.reply_audio(audio=open('.mp3','rb'),caption=ca,reply_markup=InlineKeyboardMarkup(buttons_audio))


    else:
        text2 =  'Kechirasiz, men ushbu mavzu bo\'yicha biron bir maqola topa olmayapman'
        update.message.reply_text(text2)
     

updater = Updater("REMOVED_BOT_TOKEN")
updater.dispatcher.add_handler(CommandHandler('start',start))

updater.dispatcher.add_handler(MessageHandler(Filters.text, search))
updater.dispatcher.add_handler(MessageHandler(Filters.photo, receive_photo))
updater.dispatcher.add_handler(MessageHandler(Filters.audio, receive_audio))
updater.dispatcher.add_handler(MessageHandler(Filters.video, receive_video))

updater.dispatcher.add_handler(CallbackQueryHandler(set_language))
updater.start_polling()
updater.idle()
