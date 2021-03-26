from telegram import ReplyKeyboardMarkup,InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import MessageHandler, CommandHandler, Updater, CallbackQueryHandler, Filters
import wikipedia
from googletrans import Translator
buttons2 = ReplyKeyboardMarkup([['Statistics'],['Show users']],resize_keyboard=True)
l2 = []

l = []
i2_l = []
i_l = []


translator = Translator()
buttons = [
    [
        InlineKeyboardButton('🇺🇿Uzbek🇺🇿',callback_data='uz'),
        InlineKeyboardButton('🇬🇧English🇬🇧',callback_data='en'),
        InlineKeyboardButton('🇷🇺Russia🇷🇺',callback_data='ru')
    ]
]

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
    lan = update.message.from_user.language_code
    text = 'Choose your language.'
    trans_text= translator.translate(text,dest=lan)
    update.message.reply_html(trans_text.text,reply_markup=InlineKeyboardMarkup(buttons))
    global i_l
    global l2
    global i2_l



    f = open('ID.txt', 'a')
    f.write(';'+str(f'{update.message.from_user.name}:{update.message.from_user.id}'))
    f.close()

    f = open('ID.txt','r')
    a = f.read()

    i_l=a.split(';')
    i_l.pop(0)
    i_l = list(set(i_l))

    f2 = open('id.txt', 'a')
    f2.write(';'+str(update.message.from_user.id))
    f2.close()

    f2 = open('id.txt','r')
    b = f2.read()

    i2_l=b.split(';')
    i2_l.pop(0)
    i2_l = list(set(i2_l))



def set_language(update,context):

    query = update.callback_query
    global lan
    lan = query.data
    query.message.delete()
    text = 'Til o\'rnatildi.\n Qaysi mavzuda maqola izlamoqdasiz ?.\n\n/set_lang = tilni qayta sozlash uchun'
    text2 = 'The language is set.What topic are you looking for an article on ?.\n\n/set_lang = to reset language'
    text3 = 'Язык установлен. По какой теме вы ищете статью ?.\n\n/set_lang = для сброса языка'
    if lan == 'uz':
        query.message.reply_text(text)
    elif lan == 'en':
        query.message.reply_text(text2)
    elif lan == 'ru':
        query.message.reply_text(text3)
    elif query.data=='ha1':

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
        print(r_text)
        for i in i2_l:

            try:

                update.effective_user.id = i
                context.bot.send_message(update.effective_user.id, text=r_text)

            except:
                update.effective_user.id=0
                context.bot.send_message(update.effective_user.id, text='ERROR')


def search(update,context):
    msg = update.message.text
    if lan == 'uz':
        wikipedia.set_lang('uz')
    elif lan == 'ru':
        wikipedia.set_lang('ru')
    elif lan == 'en':
        wikipedia.set_lang('en')

    if msg=='Statistics' and update.message.from_user.id==0:
        update.message.reply_text(f"Number of users = {len(set(i2_l))}",reply_markup=buttons2)
    elif msg =='Show users' and update.message.from_user.id == 0:
        update.message.reply_text(list(set(i_l)),reply_markup=buttons2)

    elif  msg[:3]=='rbt' and update.message.from_user.id==0:
        global r_text
        r_text = msg[4:]
        update.message.reply_text(r_text,reply_markup=InlineKeyboardMarkup(buttons_text))

    else:
        try:
            maqola = wikipedia.page(str(msg))
            a = maqola.summary
            if len(a) >= 1000:
                len2 = len(a)//2
                b = a[:len2]
                b2 = a[len2:]
                update.message.reply_text(b)
                update.message.reply_text(b2)
            else:
                b = a
                b2 = ''
                update.message.reply_text(b)
        except:
            text = 'Sorry, I can not find any article on this topic'
            text2 =  'Kechirasiz, men ushbu mavzu bo\'yicha biron bir maqola topa olmayapman'
            text3='Извините, я не могу найти статью по этой теме'
            if lan == 'uz':
                update.message.reply_text(text2)
            elif lan =='en':
                update.message.reply_text(text)
            elif lan =='ru':
                update.message.reply_text(text3)





def receive_photo(update,context):


    if update.message.from_user.id == 0 and update.message.caption[:3]=='rbr':
        msg = update.message.photo[-1].get_file()
        msg.download(".jpg")
        global cr
        cr = update.message.caption[4:]
        update.message.reply_photo(photo=open('.jpg','rb'),caption=cr,reply_markup=InlineKeyboardMarkup(buttons_photo))



    else:
        text = 'Sorry, I can not find any article on this topic'
        text2 =  'Kechirasiz, men ushbu mavzu bo\'yicha biron bir maqola topa olmayapman'
        text3='Извините, я не могу найти статью по этой теме'
        if lan == 'uz':
            update.message.reply_text(text2)
        elif lan =='en':
            update.message.reply_text(text)
        elif lan =='ru':
            update.message.reply_text(text3)


def receive_video(update,context):

    if update.message.from_user.id == 0 and update.message.caption[:3]=='rbv':
        msg = update.message.video.get_file()
        msg.download('.mp4')
        global cv
        cv = update.message.caption[4:]
        update.message.reply_video(video=open('.mp4','rb'),caption=cv,reply_markup=InlineKeyboardMarkup(buttons_video))


    else:
        text = 'Sorry, I can not find any article on this topic'
        text2 =  'Kechirasiz, men ushbu mavzu bo\'yicha biron bir maqola topa olmayapman'
        text3='Извините, я не могу найти статью по этой теме'
        if lan == 'uz':
            update.message.reply_text(text2)
        elif lan =='en':
            update.message.reply_text(text)
        elif lan =='ru':
            update.message.reply_text(text3)

def receive_audio(update,context):


    if update.message.from_user.id == 0 and update.message.caption[:3]=='rba':
        msg = update.message.audio.get_file()
        msg.download('.mp3')
        global ca
        ca = update.message.caption[4:]
        update.message.reply_audio(audio=open('.mp3','rb'),caption=ca,reply_markup=InlineKeyboardMarkup(buttons_audio))


    else:
        text = 'Sorry, I can not find any article on this topic'
        text2 =  'Kechirasiz, men ushbu mavzu bo\'yicha biron bir maqola topa olmayapman'
        text3='Извините, я не могу найти статью по этой теме'
        if lan == 'uz':
            update.message.reply_text(text2)
        elif lan =='en':
            update.message.reply_text(text)
        elif lan =='ru':
            update.message.reply_text(text3)

def set_lang(update,context):

    text = 'Choose your language'
    trans_text= translator.translate(text,dest=lan)
    update.message.reply_html(trans_text.text,reply_markup=InlineKeyboardMarkup(buttons))

updater = Updater("REMOVED_BOT_TOKEN")
updater.dispatcher.add_handler(CommandHandler('start',start))
updater.dispatcher.add_handler(CommandHandler('set_lang',set_lang))
updater.dispatcher.add_handler(CallbackQueryHandler(set_language))
updater.dispatcher.add_handler(MessageHandler(Filters.text, search))
updater.dispatcher.add_handler(MessageHandler(Filters.photo, receive_photo))
updater.dispatcher.add_handler(MessageHandler(Filters.audio, receive_audio))
updater.dispatcher.add_handler(MessageHandler(Filters.video, receive_video))


updater.start_polling()
updater.idle()