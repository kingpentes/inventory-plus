from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from tkinter import PhotoImage
from PIL import Image, ImageTk
import mysql.connector
import bcrypt
import re
from connection import cursor, database

root = Tk()
FrameLog = Frame(root, width= 400, height= 400, bg= 'white')
root.geometry('950x600+300+50')
root.configure(bg='#fff')
root.resizable(False,False)


def register():
    global FrameLog
    FrameLog.destroy()
    root.title('Daftar')
    root.geometry('950x600+300+50')
    root.configure(bg='#fff')
    root.resizable(False,False)


    FrameLog = Frame(root, width= 400, height= 400, bg= 'white')
    FrameLog.place(x=480,y=70)

    heading = Label(FrameLog, text="Daftar", fg= "#57a1f8", bg= "white", font= ("Segoe UI", 23, "bold"))
    heading.place(x= 125, y= 5)


    def Algoritma():
        if not re.match(r"[^@]+@[^@]+\.[^@]+", Email.get()):
            messagebox.showerror("Error", "Email tidak valid")
            return False
        
        if pw.get() != KonfirmPw.get():
            messagebox.showerror("error", "Konfirmasi password dan password berbeda")
            return False
        
        try:
            if len(pw.get()) < 8:
                kesekianKalinya()
                return False

            if not re.search("[a-z]", pw.get()) or not re.search("[A-Z]", pw.get()):
                kesekianKalinya()
                return False

            if not re.search("[0-9]", pw.get()):
                return False
            cursor.execute(f"INSERT INTO USER(username, email, password) VALUES(%s, %s, %s)", (user.get(), Email.get(), pw.get()))
            messagebox.showinfo("Sukses", "Pendaftaran Berhasil Dilakukan")
            database.commit()
            FrameLog.destroy()
            login()
        except:
            kesekianKalinya()
            return False
        
        



            
    def kesekianKalinya():
        messagebox.showerror("Error", "Password tidak memenuhi ketentuan yang ada")
        
            


    # user input email
    def on_enter(e):
        Email.delete(0, "end")

    def on_leave(e):
        name= Email.get()
        if name == "":
            Email.insert(0, "Email")
    Email = Entry(FrameLog, width= 25, fg= "black", border=0, bg= "white", font= ("Segoe UI", 11))
    Email.place(x= 40, y= 75)
    Email.insert(0, "Email")
    Frame(FrameLog, width=295, height=2, bg= "black").place(x= 25, y=107)
    Email.bind("<FocusIn>", on_enter)
    Email.bind("<FocusOut>", on_leave)
    


    #user input username
    def on_enter(e):
        user.delete(0, "end")

    def on_leave(e):
        name= user.get()
        if name == "":
            user.insert(0, "Username")
    user = Entry(FrameLog, width= 25, fg= "black", border=0, bg= "white", font= ("Segoe UI", 11))
    user.place(x=40, y=142)
    user.insert(0,"Username")
    Frame(FrameLog, width=295, height=2, bg= "black").place(x= 25, y=177)
    user.bind("<FocusIn>", on_enter)
    user.bind("<FocusOut>", on_leave)

    #user input password
    def on_enter(e):
        pw.delete(0, "end")
        pw.config(show= "*")
        
    def on_leave(e):
        name= pw.get()
        if name == "":
            pw.insert(0, "Password")

    def show_password(event):
        pw.config(show="")

    def hide_password(event):
        pw.config(show="*")
        pwBttn.config(text="Show Password")

    pw = Entry(FrameLog, width= 25, fg= "black", border=0, bg= "white", font= ("Segoe UI", 11))
    pw.place(x=40, y=206)
    pw.insert(0,"Password")
    Frame(FrameLog, width=295, height=2, bg= "black").place(x= 25, y=241)
    pw.bind("<FocusIn>", on_enter)
    pw.bind("<FocusOut>", on_leave)
    password = pw.get()
    pwBttn = Button(FrameLog,text= "Show Password", border= 0, bg= "white", cursor= "hand2", fg= "blue")
    pwBttn.place(x=300 , y=206)

    pwBttn.bind('<ButtonPress>', show_password)
    pwBttn.bind('<ButtonRelease>', hide_password)

    # user input konfirmasi password
    def on_enter(e):
        KonfirmPw.delete(0, "end")
        KonfirmPw.config(show= "*")
    def on_leave(e):
        name= KonfirmPw.get()
        if name == "":
            KonfirmPw.insert(0, "Konfirmasi Password")

    def show_KonfirmPassword(event):
        KonfirmPw.config(show="")

    def hide_KonfirmPassword(event):
        KonfirmPw.config(show="*")
        KonfirmPwBttn.config(text="Show Password")



    KonfirmPw = Entry(FrameLog, width= 25, fg= "black", border=0, bg= "white", font= ("Segoe UI", 11))
    KonfirmPw.place(x=40, y=270)
    KonfirmPw.insert(0,"Konfirmasi Password")
    Frame(FrameLog, width=295, height=2, bg= "black").place(x= 25, y=305)
    KonfirmPw.bind("<FocusIn>", on_enter)
    KonfirmPw.bind("<FocusOut>", on_leave)
    KonfirmPwBttn = Button(FrameLog,text= "Show Password", border= 0, bg= "white", cursor= "hand2", fg= "blue")
    KonfirmPwBttn.place(x=300 , y= 270)

    KonfirmPwBttn.bind('<ButtonPress>', show_KonfirmPassword)
    KonfirmPwBttn.bind('<ButtonRelease>', hide_KonfirmPassword)


    # tombol daftar
    registerButton = Button(FrameLog, width= 39, pady= 7, text= "Daftar", bg="#57a1f8", fg= "white", border= 0, cursor= "hand2", command=Algoritma).place(x=35, y=320)

    


    # tombol pindah halaman
    label = Label(FrameLog, text= "Sudah Punya Akun?", fg="black", bg= "white", font=("Segoe UI", 9))
    label.place(x= 35, y= 365)
    Login = Button(FrameLog, text= "Login", border= 0, bg= "white", cursor= "hand2", fg= "blue", command= login)
    Login.place(x= 146, y= 365)

def login ():
    global FrameLog, img
    


    root.title('login')
    root.geometry('950x600+300+50')
    root.configure(bg='#fff')
    root.resizable(False,False)


    # logo Kelompok
  
    logo = Image.open("Inventory.png")
    resized_img = logo.resize((400,400))
    img = ImageTk.PhotoImage(resized_img)
    Label(root,image=img, bg= "white").place(x=50, y=50)


    # membuat frame utama
    FrameLog = Frame(root, width= 700, height= 700, bg= 'white')
    FrameLog.place(x=480,y=70)

    heading = Label(FrameLog, text="Login", fg= "#57a1f8", bg= "white", font= ("Segoe UI", 23, "bold"))
    heading.place(x= 125, y= 5)

    def membacaData():
        cursor.execute(f"SELECT id FROM user WHERE username='{user.get()}' AND password = '{pw.get()}'")
        result = cursor.fetchone()
        if result:
            messagebox.showinfo("sukses", "Login berhasil")
            
        else:
            messagebox.showerror("gagal", "Username atau Password salah")

    #user input email
    def on_enter(e):
        user.delete(0, "end")

    def on_leave(e):
        name= user.get()
        if name == "":
            user.insert(0, "Username")
    user = Entry(FrameLog, width= 25, fg= "black", border=0, bg= "white", font= ("Segoe UI", 11))
    user.place(x=40, y=75)
    user.insert(0,"Username")
    Frame(FrameLog, width=295, height=2, bg= "black").place(x= 25, y=107)
    user.bind("<FocusIn>", on_enter)
    user.bind("<FocusOut>", on_leave)

    #user input password
    def show_password(event):
        pw.config(show="")

    def hide_password(event):
        pw.config(show="*")
        pwBttn.config(text="Show Password")


    def on_enter(event): 
        pw.delete(0, "end")
        pw.config(show= "*")

    def on_leave(event):
        name= pw.get()
        if name == "":
            pw.insert(0, "Password")


    pw = Entry(FrameLog, width= 25, fg= "black", border=0, bg= "white", font= ("Segoe UI", 11))
    pw.place(x=40, y=160)
    pw.insert(0,"Password")
    Frame(FrameLog, width=295, height=2, bg= "black").place(x= 25, y=192)
    pw.bind("<FocusIn>", on_enter)
    pw.bind("<FocusOut>", on_leave)
    pwBttn = Button(FrameLog,text= "Show Password", border= 0, bg= "white", cursor= "hand2", fg= "blue")
    pwBttn.place(x=300 , y= 160)

    pwBttn.bind('<ButtonPress>', show_password)
    pwBttn.bind('<ButtonRelease>', hide_password)


    # tombol login
    Button(FrameLog, width= 39, pady= 7, text= "Login", bg="#57a1f8", fg= "white", border= 0, cursor= "hand2", command= membacaData).place(x=35, y=204)

    # tombol pindah halaman
    label = Label(FrameLog, text= "Belum Punya Akun?", fg="black", bg= "white", font=("Segoe UI", 9))
    label.place(x= 35, y= 260)
    Daftar = Button(FrameLog, text= "Daftar", border= 0, bg= "white", cursor= "hand2", fg= "blue", command= register)
    Daftar.place(x= 146, y= 260)
    label2 = Label(FrameLog, text= "Lupa Kata Sandi?", fg="black", bg= "white", font=("Segoe UI", 9))
    label2.place(x= 35, y= 290)
    Lupa = Button(FrameLog, text= "Forgot Password", border= 0, bg= "white", cursor= "hand2", fg= "blue", command= ForgotPassword)
    Lupa.place(x= 130, y= 290)


def ForgotPassword ():
    global FrameLog
    FrameLog.destroy()

    root.title('Forgot Password')
    root.geometry('950x600+300+50')
    root.configure(bg='#fff')
    root.resizable(False,False)


    # logo
    # img = PhotoImage(file= "Inventory.png")
    # img.resize((400, 400))
    # Label(root,image=img, bg= "white").place(x=50, y=50)

    # membuat frame utama
    FrameLog = Frame(root, width= 1000, height= 1000, bg= 'white')
    FrameLog.place(x=480,y=70)

    heading = Label(FrameLog, text="Forgot Password", fg= "#57a1f8", bg= "white", font= ("Segoe UI", 23, "bold"))
    heading.place(x= 50, y= 5)

    #user input email
    def on_enter(e):
        email.delete(0, "end")

    def on_leave(e):
        name= email.get()
        if name == "":
            email.insert(0, "Username")
    email = Entry(FrameLog, width= 25, fg= "black", border=0, bg= "white", font= ("Segoe UI", 11))
    email.place(x=40, y=75)
    email.insert(0,"Username")
    Frame(FrameLog, width=295, height=2, bg= "black").place(x= 25, y=107)
    email.bind("<FocusIn>", on_enter)
    email.bind("<FocusOut>", on_leave)

    #user input Kode otp
    def on_enter(e):
        kode.delete(0, "end")

    def on_leave(e):
        name= kode.get()
        if name == "":
            kode.insert(0, "Kode OTP")
    kode = Entry(FrameLog, width= 25, fg= "black", border=0, bg= "white", font= ("Segoe UI", 11))
    kode.place(x=40, y=142)
    kode.insert(0,"Kode OTP")
    Frame(FrameLog, width=295, height=2, bg= "black").place(x= 25, y=10+174)
    kode.bind("<FocusIn>", on_enter)
    kode.bind("<FocusOut>", on_leave)


    #user input password
    def on_enter(e):
        pw.delete(0, "end")
        pw.config(show= "*")
    def on_leave(e):
        name= pw.get()
        if name == "":
            pw.insert(0, "Password")

    def show_password(event):
        pw.config(show="")

    def hide_password(event):
        pw.config(show="*")
        pwBttn.config(text="Show Password")

    pw = Entry(FrameLog, width= 25, fg= "black", border=0, bg= "white", font= ("Segoe UI", 11))
    pw.place(x=40, y=206)
    pw.insert(0,"Password")
    Frame(FrameLog, width=295, height=2, bg= "black").place(x= 25, y=241)
    pw.bind("<FocusIn>", on_enter)
    pw.bind("<FocusOut>", on_leave)
    pwBttn = Button(FrameLog,text= "Show Password", border= 0, bg= "white", cursor= "hand2", fg= "blue")
    pwBttn.place(x=300 , y=206)

    pwBttn.bind('<ButtonPress>', show_password)
    pwBttn.bind('<ButtonRelease>', hide_password)

    # user input konfirmasi password
    def on_enter(e):
        KonfirmPw.delete(0, "end")
        KonfirmPw.config(show= "*")

    def on_leave(e):
        name= KonfirmPw.get()
        if name == "":
            KonfirmPw.insert(0, "Konfirmasi Password")

    def show_password(event):
        KonfirmPw.config(show="")

    def hide_password(event):
        KonfirmPw.config(show="*")
        KonfirmPwBttn.config(text="Show Password")



    KonfirmPw = Entry(FrameLog, width= 25, fg= "black", border=0, bg= "white", font= ("Segoe UI", 11))
    KonfirmPw.place(x=40, y=270)
    KonfirmPw.insert(0,"Konfirmasi Password")
    Frame(FrameLog, width=295, height=2, bg= "black").place(x= 25, y=305)
    KonfirmPw.bind("<FocusIn>", on_enter)
    KonfirmPw.bind("<FocusOut>", on_leave)
    KonfirmPwBttn = Button(FrameLog,text= "Show Password", border= 0, bg= "white", cursor= "hand2", fg= "blue")
    KonfirmPwBttn.place(x=300 , y= 270)

    KonfirmPwBttn.bind('<ButtonPress>', show_password)
    KonfirmPwBttn.bind('<ButtonRelease>', hide_password)


    # tombol Konfirmasi
    Button(FrameLog, width= 39, pady= 7, text= "Konfirmasi", bg="#57a1f8", fg= "white", border= 0, cursor= "hand2").place(x=35, y=340)

    # tombol pindah halaman

    label2 = Label(FrameLog, text="Sudah Punya Akun?", fg="black", bg="white", font=("Segoe UI", 9))
    label2.place(x=35, y=380)
    Lupa = Button(FrameLog, text="Login", border=0, bg="white", cursor="hand2", fg="blue", command= login)
    Lupa.place(x=146, y=380)

login()
root.mainloop()


