from tkinter import *
from tkinter import messagebox, simpledialog
from PIL import Image, ImageTk
import re
import base64
import os
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
import pyotp
from connection import cursor, database

root = Tk()
# FrameLog = Frame(root, width= 400, height= 400, bg= 'white')
# root.geometry('950x600+300+50')
# root.configure(bg='#fff')
# root.resizable(False,False)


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


    def ketentuanEmail():
        email_value = Email.get()
        if not re.match(r"[^@]+@[^@]+\.[^@]+", email_value):
            messagebox.showerror("Error", "Email tidak valid")
            return False
        
        if pw.get() != KonfirmPw.get():
            messagebox.showerror("error", "Konfirmasi password dan password berbeda")
            return False
        
        if PasswordCheck(pw.get()) == False:
            kesekianKalinya()
            return
        simpanDatabase()


    

    def strongPassword(password):
        # memeriksa kecocokkan dengan password yang dimasukkan pengguna
        try:
            if len(password) < 8:
                kesekianKalinya()
                return False

            if not re.search("[a-z]", password) or not re.search("[A-Z]", password):
                kesekianKalinya()
                return False

            if not re.search("[0-9]", password):
                return False

            return True
        except:
            kesekianKalinya()
            return False

            
    def kesekianKalinya():
        messagebox.showerror("Error", "Password tidak memenuhi ketentuan yang ada")
        

    def PasswordCheck(password):
        if not strongPassword(password):
            return False

        else:
            return True

    def simpanDatabase():
        cursor.execute(f"INSERT INTO USER(username, email, password) VALUES(%s, %s, %s)", (user.get(), Email.get(), pw.get()))
        messagebox.showinfo("Sukses", "Pendaftaran Berhasil Dilakukan")
        database.commit()

        FrameLog.destroy()
        login()
            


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
    registerButton = Button(FrameLog, width= 39, pady= 7, text= "Daftar", bg="#57a1f8", fg= "white", border= 0, cursor= "hand2", command=ketentuanEmail).place(x=35, y=320)

    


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


def ForgotPassword():
    """
    Function to handle the Forgot Password functionality.

    This function destroys the existing login frame, creates a new frame for the Forgot Password page,
    and sets up the necessary UI elements such as labels, entry fields, and buttons.
    It also handles the logic for sending an OTP (One-Time Password) to the user's email address,
    verifying the OTP entered by the user, and updating the password in the database.

    Args:
        None

    Returns:
        None
    """
    global FrameLog, kodeOtp

    FrameLog.destroy()

    root.title('Forgot Password')
    root.geometry('950x600+300+50')
    root.configure(bg='#fff')
    root.resizable(False, False)

    FrameLog = Frame(root, width=1000, height=1000, bg='white')
    FrameLog.place(x=480, y=70)

    # Rest of the code...
def ForgotPassword():
    global FrameLog, kodeOtp

    FrameLog.destroy()

    root.title('Forgot Password')
    root.geometry('950x600+300+50')
    root.configure(bg='#fff')
    root.resizable(False, False)

    FrameLog = Frame(root, width=1000, height=1000, bg='white')
    FrameLog.place(x=480, y=70)

    heading = Label(FrameLog, text="Forgot Password", fg="#57a1f8", bg="white", font=("Segoe UI", 23, "bold"))
    heading.place(x=50, y=5)

    def on_enter(e):
        email.delete(0, "end")

    def on_leave(e):
        name = email.get()
        if name == "":
            email.insert(0, "Email")

    email = Entry(FrameLog, width=25, fg="black", border=0, bg="white", font=("Segoe UI", 11))
    email.place(x=40, y=75)
    email.insert(0, "Email")
    Frame(FrameLog, width=295, height=2, bg="black").place(x=25, y=107)
    SendOtpBttn = Button(FrameLog, text= "Kirim OTP", border= 0, bg= "white", fg= "blue", command=lambda: pengiriman_otp())
    SendOtpBttn.place(x=300, y=75)
    def pengiriman_otp():
        # Load credentials
        
        creds = None
        if os.path.exists('token.json'):
            creds = Credentials.from_authorized_user_file('token.json')
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                flow = InstalledAppFlow.from_client_secrets_file(
                    'client_secret_1072127575561-1t7j5p66jjl3i9mp5tirk96jiqb3109a.apps.googleusercontent.com.json',
                    ['https://www.googleapis.com/auth/gmail.send'])
                creds = flow.run_local_server(port=0)
            with open('token.json', 'w') as token:
                token.write(creds.to_json())

        service = build('gmail', 'v1', credentials=creds)

        # Send an email
        PenerimaEmail = email.get()
        secret = pyotp.random_base32()
        print(secret)
        totp = pyotp.TOTP(secret)
        otpCode = totp.now()

        subject = "Your OTP Code"
        kodeOtp = otpCode

        emailBody = f"Hello, \n\n Your OTP code is: {kodeOtp}"
        msg = f"From: <hadriharazit2721@gmail.com>\nTo: {PenerimaEmail}\nSubject: {subject}\n\n{emailBody}"
        raw_message = base64.urlsafe_b64encode(msg.encode('utf-8')).decode('utf-8')

        message = {'raw': raw_message}
        message = service.users().messages().send(userId='me', body=message).execute()
        print('Message Id: %s' % message['id'])
        PenerimaEmail = ""
        kode = simpledialog.askstring("verifikasi", "masukkan OTP yang telah diberikan: ")
        if kodeOtp == kode:
            email.config(state= 'disabled')
            messagebox.showinfo("Sukses", "kode OTP berhasil diverifikasi, jangan lupa masukkan email kembali")
            pw.config(state='normal')
            KonfirmPw.config(state='normal')
        else:
            messagebox.showerror("Gagal", "Kode OTP tidak valid")
            return False
    
    def Algoritma():
        if pw.get() == KonfirmPw.get():
            print(f"{email.get()}")
            cursor.execute(f"UPDATE user SET password='{pw.get()}' WHERE email='{email.get()}'")
            result = database.commit()
            messagebox.showinfo("Berhasil", "Silahkan Coba Login")
    
        else:
            messagebox.showerror("Gagal, Password dan Konfirmasi Password berbeda")
    email.bind("<FocusIn>", on_enter)
    email.bind("<FocusOut>", on_leave)


    def on_enter(e):
        pw.delete(0, "end")
        pw.config(show="*")

    def on_leave(e):
        name = pw.get()
        if name == "":
            pw.insert(0, "Password")

    def show_password(event):
        pw.config(show="")

    def hide_password(event):
        pw.config(show="*")
        pwBttn.config(text="Show Password")

    pw = Entry(FrameLog, width=25, fg="black", border=0, bg="white", font=("Segoe UI", 11))
    pw.place(x=40, y=206)
    pw.insert(0, "Password")
    Frame(FrameLog, width=295, height=2, bg="black").place(x=25, y=241)
    pw.bind("<FocusIn>", on_enter)
    pw.bind("<FocusOut>", on_leave)
    pwBttn = Button(FrameLog, text="Show Password", border=0, bg="white", cursor="hand2", fg="blue")
    pwBttn.place(x=300, y=206)

    pwBttn.bind('<ButtonPress>', show_password)
    pwBttn.bind('<ButtonRelease>', hide_password)

    def on_enter(e):
        KonfirmPw.delete(0, "end")
        KonfirmPw.config(show="*")

    def on_leave(e):
        name = KonfirmPw.get()
        if name == "":
            KonfirmPw.insert(0, "Konfirmasi Password")

    def show_KonfirmPassword(event):
        KonfirmPw.config(show="")

    def hide_KonfirmPassword(event):
        KonfirmPw.config(show="*")
        KonfirmPwBttn.config(text="Show Password")

    KonfirmPw = Entry(FrameLog, width=25, fg="black", border=0, bg="white", font=("Segoe UI", 11))
    KonfirmPw.place(x=40, y=270)
    KonfirmPw.insert(0, "Konfirmasi Password")
    Frame(FrameLog, width=295, height=2, bg="black").place(x=25, y=305)
    KonfirmPwBttn = Button(FrameLog, text="Show Password", border=0, bg="white", cursor="hand2", fg="blue")
    KonfirmPwBttn.place(x=300, y=270)

    KonfirmPwBttn.bind('<ButtonPress>', show_KonfirmPassword)
    KonfirmPwBttn.bind('<ButtonRelease>', hide_KonfirmPassword)

    pw.config(state='disabled')
    KonfirmPw.config(state='disabled')


    submitBtn = Button(FrameLog, width=39, pady=7, text="Submit", bg="#57a1f8", fg="white", border=0, cursor="hand2", command=Algoritma)
    submitBtn.place(x=35, y=320)

    label = Label(FrameLog, text="Sudah Punya Akun?", fg="black", bg="white", font=("Segoe UI", 9))
    label.place(x=35, y=365)
    Login = Button(FrameLog, text="Login", border=0, bg="white", cursor="hand2", fg="blue", command=login)
    Login.place(x=146, y=365)


login()
root.mainloop()
