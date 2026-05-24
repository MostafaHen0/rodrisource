# 🔥 Rodrigo Userbot

> أقوى سورس يوزربوت تليثون في الكون  
> المطور: @M_A_171 | القناة: @x_aa_a | الجروب: @f_g_d_d

---

## ⚡ المتطلبات

- Python 3.10+
- حساب تليجرام عادي (مش بوت)
- API_ID و API_HASH من [my.telegram.org](https://my.telegram.org)

---

## 🚀 طريقة التنصيب

### 1. احصل على API Keys
1. روح على [my.telegram.org](https://my.telegram.org)
2. اختار **API development tools**
3. انسخ `API_ID` و `API_HASH`

### 2. احصل على Session String
```bash
python3 get_session.py
```

### 3. إعداد الكونفيج
```bash
cp config.env.example config.env
nano config.env
```

أملأ البيانات:
```
API_ID=12345678
API_HASH=your_api_hash
SESSION_STRING=your_session_string
OWNER_ID=your_telegram_id
PREFIX=.
```

### 4. تثبيت المتطلبات
```bash
pip3 install -r requirements.txt
```

### 5. تشغيل السورس
```bash
python3 -m rodrigo
```

---

## 🏭 مصنع التنصيب (للمالك فقط)

```bash
chmod +x install.sh
./install.sh
```

> فقط المالك اللي عنده كلمة المرور يقدر يستخدم المصنع

---

## 📋 الأوامر (300+)

### 👑 Admin
| الأمر | الوظيفة |
|-------|---------|
| `.ban` | بان يوزر |
| `.unban` | أنبان |
| `.kick` | كيك |
| `.mute` | ميوت |
| `.unmute` | فك ميوت |
| `.promote` | ترقية لأدمن |
| `.demote` | إلغاء ترقية |
| `.pin` | تثبيت رسالة |
| `.unpin` | فك تثبيت |
| `.del` | حذف رسالة |
| `.purge` | حذف كمية رسائل |
| `.warn` | تحذير |
| `.unwarn` | فك تحذير |
| `.warns` | عرض التحذيرات |
| `.adminlist` | قائمة الأدمنز |
| `.banall` | بان الكل |
| `.muteall` | ميوت الكل |
| `.report` | بلاغ للأدمنز |

### 🎭 Fun
`.slap` `.hug` `.pat` `.kiss` `.poke` `.bite` `.punch` `.shoot` `.lick` `.cuddle` `.wave` `.blush` `.cry` `.laugh` `.dance` `.love` `.angry` `.dice` `.flip` `.rps` `.magic8` `.fortune` `.joke` `.quote` `.rate` `.iq` `.wouldyourather` `.truth` `.dare` `.shrug` `.tableflip` `.lenny` `.zalgo` `.aesthetic` `.spinner`

### 🔧 Utils
`.calc` `.translate` `.wiki` `.weather` `.b64encode` `.b64decode` `.binary` `.hex` `.morse` `.reverse` `.upper` `.lower` `.bold` `.italic` `.mono` `.spoiler` `.count` `.time` `.date` `.say` `.echo` `.paste` `.short` `.roman` `.ytsearch` `.google`

### ℹ️ Info
`.id` `.userinfo` `.chatinfo` `.botinfo` `.sysinfo` `.ping` `.dc` `.neofetch` `.uptime` `.speedtest` `.myid` `.profile`

### 🎞️ Media
`.kang` `.tofile` `.togif` `.dl` `.forward` `.caption` `.save` `.upload`

### 🎮 Games
`.slots` `.roulette` `.quiz` `.riddle` `.trivia` `.guess` `.roll` `.number` `.choose` `.battle` `.emoji`

### 😴 AFK
`.afk` `.afkoff`

### ⏰ Schedule
`.remind` `.timer` `.countdown` `.slowmode` `.at` `.delay`

### 👥 Group
`.settitle` `.setdesc` `.members` `.link` `.leave` `.chats` `.lock` `.unlock` `.gban` `.ungban` `.gbanlist`

### 📝 Notes
`.save` `.get` `.clear` `.notes` `.clearall`

### 🔍 Filters
`.filter` `.filters` `.stop` `.stopall` `.blacklist` `.unblacklist` `.blacklists`

### 👋 Welcome
`.setwelcome` `.resetwelcome` `.setgoodbye` `.resetgoodbye` `.setrules` `.rules`

### 👤 Owner
`.broadcast` `.addsudo` `.delsudo` `.sudos` `.block` `.unblock` `.stats` `.leaveall` `.users`

### 💻 Dev (للمالك فقط)
`.eval` `.exec` `.bash` `.pip` `.restart` `.update` `.setvar` `.getvar` `.delvar` `.vars` `.debug`

### 🛠️ Tools
`.help` `.cmds` `.hash` `.password` `.bio` `.setbio` `.setname` `.username` `.qr` `.tts` `.contacts` `.unread` `.online` `.offline` `.typing` `.invite`

---

## ⚙️ إعداد الخدمة (SystemD)

```bash
sudo cp rodrigo.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable rodrigo
sudo systemctl start rodrigo
sudo systemctl status rodrigo
```

---

## 📞 التواصل

- **المطور:** @M_A_171
- **القناة:** @x_aa_a
- **الجروب:** @f_g_d_d

---

**🔥 Rodrigo Userbot - أقوى سورس في الكون**
