from tkinter import *
from tkinter import messagebox
import webbrowser
import os
import sys

try:
    from PIL import Image, ImageTk
except ImportError:
    messagebox.showerror("خطأ", "مكتبة Pillow غير مثبتة.\nثبّتها عبر: pip install Pillow")
    sys.exit()

# ==========================================================
#  المسارات: كل شيء نسبي لمكان الملف نفسه (لا حاجة لتعديل
#  المسارات يدوياً عند نقل المشروع لجهاز آخر)
# ==========================================================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")

ICON_PATH = os.path.join(ASSETS_DIR, "icone.ico")
LOGO_PATH = os.path.join(ASSETS_DIR, "logo.png")
LOGO2_PATH = os.path.join(ASSETS_DIR, "loge2.png")

# روابط التواصل
LINKS = {
    "facebook": "https://www.facebook.com/39.Tarek/",
    "youtube": "https://www.youtube.com/@Tarek.39Dz",
    "instagram": "https://www.instagram.com/39Tarek/",
}

# بيانات الدخول (لأغراض تجريبية فقط - في مشروع حقيقي تُحفظ مشفّرة بقاعدة بيانات)
VALID_USERNAME = "admin1"
VALID_PASSWORD = "1234"
MAX_ATTEMPTS = 3

login_attempts = 0


# ==========================================================
#  الدوال
# ==========================================================
def open_link(key):
    webbrowser.open_new(LINKS[key])


def about_project():
    messagebox.showinfo(
        "لمحة عن المشروع",
        "مشروع سوبر ماركت\n"
        "للمبرمج : طارق\n\n"
        "وسائل الاتصال بنا:\n"
        f"فيسبوك: {LINKS['facebook']}\n"
        f"يوتيوب: {LINKS['youtube']}\n"
        f"إنستغرام: {LINKS['instagram']}",
    )


def about_developer():
    messagebox.showinfo("قناتنا على يوتيوب", f"قناتنا على يوتيوب: {LINKS['youtube']}")


def toggle_password():
    """إظهار/إخفاء كلمة المرور"""
    if En2.cget("show") == "*":
        En2.config(show="")
        toggle_btn.config(text="🙈")
    else:
        En2.config(show="*")
        toggle_btn.config(text="👁")


def login(event=None):
    global login_attempts
    user = En1.get().strip()
    pwd = En2.get().strip()

    if not user or not pwd:
        messagebox.showwarning("تنبيه", "الرجاء إدخال اسم المستخدم وكلمة المرور.")
        return

    if user == VALID_USERNAME and pwd == VALID_PASSWORD:
        messagebox.showinfo("نجاح", "تم تسجيل الدخول بنجاح!")
        login_attempts = 0
        En1.delete(0, END)
        En2.delete(0, END)
        # هنا بإمكانك فتح نافذة الواجهة الرئيسية للبرنامج بعد نجاح الدخول
        # pro.destroy()
        # open_main_window()
    else:
        login_attempts += 1
        remaining = MAX_ATTEMPTS - login_attempts
        if remaining > 0:
            messagebox.showerror(
                "خطأ", f"اسم المستخدم أو كلمة المرور غير صحيحة.\nمحاولات متبقية: {remaining}"
            )
        else:
            messagebox.showerror("محظور", "تم تجاوز عدد المحاولات المسموح بها. سيتم إغلاق البرنامج.")
            pro.destroy()


def confirm_exit():
    if messagebox.askyesno("تأكيد", "هل تريد فعلاً إغلاق البرنامج؟"):
        pro.destroy()


def load_image(path, size=None):
    """تحميل صورة مع تجاوز الخطأ إذا الملف غير موجود"""
    try:
        img = Image.open(path)
        if size:
            img = img.resize(size)
        return ImageTk.PhotoImage(img)
    except Exception:
        return None


def add_hover(btn, normal_bg, hover_bg):
    btn.bind("<Enter>", lambda e: btn.config(bg=hover_bg))
    btn.bind("<Leave>", lambda e: btn.config(bg=normal_bg))


def center_window(win, width, height):
    screen_w = win.winfo_screenwidth()
    screen_h = win.winfo_screenheight()
    x = (screen_w // 2) - (width // 2)
    y = (screen_h // 2) - (height // 2)
    win.geometry(f"{width}x{height}+{x}+{y}")


# ==========================================================
#  النافذة الرئيسية
# ==========================================================
pro = Tk()
WIDTH, HEIGHT = 800, 450
center_window(pro, WIDTH, HEIGHT)
pro.resizable(False, False)
pro.title("SUPER MARKET SYSTEM")

if os.path.exists(ICON_PATH):
    try:
        pro.iconbitmap(ICON_PATH)
    except Exception:
        pass

title = Label(pro, text="SUPER MARKET SYSTEM", bg="black", font=("arial", 20, "bold"), fg="gold")
title.pack(fill=X)

# ---------------- اللوحة الجانبية ----------------
F1 = Frame(pro, width=230, height=420, bg="#35aace")
F1.place(x=570, y=37)

Label(F1, text="مشروع سوبر ماركت", bg="#35aace", fg="white", font=("tajawal", 12, "bold")).place(x=42, y=10)
Label(F1, text="للمبرمج : طارق", bg="#35aace", fg="white", font=("tajawal", 12, "bold")).place(x=52, y=50)
Label(F1, text="وسائل الاتصال بــنا", bg="#35aace", fg="white", font=("tajawal", 12, "bold")).place(x=50, y=90)

btn_style = dict(width=26, bg="#DBA901", fg="black", font=("tajawal", 11, "bold"), relief="flat", cursor="hand2")

B1 = Button(F1, text="حسابنا على الفيس بوك", command=lambda: open_link("facebook"), **btn_style)
B1.place(x=6, y=130)

B2 = Button(F1, text="حسابنا على يوتيوب", command=lambda: open_link("youtube"), **btn_style)
B2.place(x=6, y=177)

B3 = Button(F1, text="حسابنا على الإنستغرام", command=lambda: open_link("instagram"), **btn_style)
B3.place(x=6, y=225)

B4 = Button(F1, text="لمحة عن المشروع", command=about_project, **btn_style)
B4.place(x=6, y=272)

B5 = Button(F1, text="لمحة عن المطور", command=about_developer, **btn_style)
B5.place(x=6, y=319)

B6 = Button(F1, text="اغلاق البرنامج", command=confirm_exit, **btn_style)
B6.place(x=6, y=366)

for b in (B1, B2, B3, B4, B5, B6):
    add_hover(b, "#DBA901", "#F0C13A")

# ---------------- الشعار الرئيسي ----------------
photo = load_image(LOGO_PATH)
if photo:
    imo = Label(pro, image=photo, bg="black")
    imo.image = photo
    imo.place(x=120, y=43, width=308, height=270)
else:
    Label(pro, text="LOGO", bg="black", fg="gold", font=("arial", 24, "bold")).place(
        x=120, y=43, width=308, height=270
    )

# ---------------- منطقة تسجيل الدخول ----------------
F2 = Frame(pro, width=570, height=120, bg="#35aace")
F2.place(x=0, y=330)

photo1 = load_image(LOGO2_PATH, size=(110, 110))
if photo1:
    imo1 = Label(pro, image=photo1)
    imo1.image = photo1
    imo1.place(x=450, y=325, width=110, height=110)

Label(F2, text="اسم المستخدم", bg="#100343", fg="gold", font=("tajawal", 12, "bold")).place(x=350, y=25)
Label(F2, text="كلمة المرور", bg="#100343", fg="gold", font=("tajawal", 12, "bold")).place(x=350, y=65)

En1 = Entry(F2, font=("tajawal", 12), justify="center")
En1.place(x=130, y=25, width=200)

En2 = Entry(F2, font=("tajawal", 12), show="*", justify="center")
En2.place(x=130, y=65, width=170)

toggle_btn = Button(F2, text="👁", bg="#35aace", fg="white", relief="flat", cursor="hand2", command=toggle_password)
toggle_btn.place(x=305, y=63, width=25, height=25)

B = Button(
    F2,
    text="تسجيل الدخول",
    height=3,
    width=9,
    bg="#DBA901",
    fg="black",
    font=("tajawal", 12, "bold"),
    relief="flat",
    cursor="hand2",
    command=login,
)
B.place(x=10, y=20)
add_hover(B, "#DBA901", "#F0C13A")

# دعم الضغط على Enter لتسجيل الدخول من أي حقل
pro.bind("<Return>", login)
En1.focus_set()

pro.mainloop()
