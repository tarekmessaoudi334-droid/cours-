from tkinter import *
import webbrowser

pro = Tk()
pro.geometry('800x450+280+50')
pro.resizable(False, False)
pro.title('SUPERMARKET')

pro.iconbitmap('C:\\Users\\star\\Desktop\\سوبر ماركت\\icone.ico')

title = Label(pro, text='SUPER MARKET SYSTEM', bg='black', font=('arial', 20, 'bold'), fg='gold')
title.pack(fill=X)

# الإطار الجانبي
F1 = Frame(pro, width=230, height=420, bg='red')
F1.place(x=570, y=37)

title1 = Label(F1, text='مشروع سوبر ماركت', bg='red', fg='white', font=('tajawal', 12, 'bold'))
title1.place(x=42, y=10)

title2 = Label(F1, text='للمبرمج : طارق', bg='red', fg='white', font=('tajawal', 12, 'bold'))
title2.place(x=52, y=50)

title3 = Label(F1, text='وسائل الاتصال بــنا', bg='red', fg='white', font=('tajawal', 12, 'bold'))
title3.place(x=50, y=90)

# وظائف الأزرار
def open_facebook():
    webbrowser.open("https://www.facebook.com/")

def open_twitter():
    webbrowser.open("https://www.twitter.com/")

def open_instagram():
    webbrowser.open("https://www.instagram.com/")

# الأزرار
B1 = Button(F1, text='حسابنا على الفيس بوك', width=26, bg='white', fg='black', font=('tajawal', 11, 'bold'), command=open_facebook)
B1.place(x=6, y=130)

B2 = Button(F1, text='حسابنا على تويتر', width=26, bg='white', fg='black', font=('tajawal', 11, 'bold'), command=open_twitter)
B2.place(x=6, y=177)

B3 = Button(F1, text='حسابنا على إنستغرام', width=26, bg='white', fg='black', font=('tajawal', 11, 'bold'), command=open_instagram)
B3.place(x=6, y=224)

pro.mainloop()
