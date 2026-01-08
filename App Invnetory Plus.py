from tkinter import *
from tkinter import messagebox, simpledialog, ttk, Toplevel, Image
import random
import string
import datetime as dt
import time
import re
import base64
import os
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
import pyotp
from connection import cursor, database
from barcode import EAN13
from barcode.writer import ImageWriter
from PIL import ImageTk, Image as PILImage

root = Tk()


def register():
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
    Button(FrameLog, width= 39, pady= 7, text= "Daftar", bg="#57a1f8", fg= "white", border= 0, cursor= "hand2", command=ketentuanEmail).place(x=35, y=320)
    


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

  
    logo = PILImage.open("Inventory.png")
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
            root.destroy()
            dashboard()
            
        else:
            messagebox.showerror("gagal", "Username atau Password salah")

    #user input email
    def on_enter(e):
        user.delete(0, "end")

    def on_leave(event):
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
    global FrameLog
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
    SendOtpBttn = Button(FrameLog, text= "Kirim OTP", border= 0, bg= "white", fg= "blue", cursor= "hand2", command=lambda: pengiriman_otp())
    SendOtpBttn.place(x=300, y=75)
    def pengiriman_otp():
        if os.path.exists('token.json'):
            creds = Credentials.from_authorized_user_file('token.json')

        service = build('gmail', 'v1', credentials=creds)

        # membuat email
        PenerimaEmail = email.get()
        secret = pyotp.random_base32()
        totp = pyotp.TOTP(secret)
        otpCode = totp.now()

        subject = "Your OTP Code"
        kodeOtp = otpCode

        emailBody = f"Hello, \n\n Your OTP code is: {kodeOtp}"
        msg = f"From: <kingkriuk32@gmail.com>\nTo: {PenerimaEmail}\nSubject: {subject}\n\n{emailBody}"
        raw_message = base64.urlsafe_b64encode(msg.encode('utf-8')).decode('utf-8')

        message = {'raw': raw_message}
        message = service.users().messages().send(userId='me', body=message).execute()
        print('Message Id: %s' % message['id'])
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
    pw.place(x=40, y=142)
    pw.insert(0, "Password")
    Frame(FrameLog, width=295, height=2, bg="black").place(x=25, y=177)
    pw.bind("<FocusIn>", on_enter)
    pw.bind("<FocusOut>", on_leave)
    pwBttn = Button(FrameLog, text="Show Password", border=0, bg="white", cursor="hand2", fg="blue")
    pwBttn.place(x=300, y=142)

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
    KonfirmPw.place(x=40, y=206)
    KonfirmPw.insert(0, "Konfirmasi Password")
    Frame(FrameLog, width=295, height=2, bg="black").place(x=25, y=241)
    KonfirmPwBttn = Button(FrameLog, text="Show Password", border=0, bg="white", cursor="hand2", fg="blue")
    KonfirmPwBttn.place(x=300,y=206)

    KonfirmPwBttn.bind('<ButtonPress>', show_KonfirmPassword)
    KonfirmPwBttn.bind('<ButtonRelease>', hide_KonfirmPassword)

    pw.config(state='disabled')
    KonfirmPw.config(state='disabled')


    submitBtn = Button(FrameLog, width=39, pady=7, text="Submit", bg="#57a1f8", fg="white", border=0, cursor="hand2", command=Algoritma)
    submitBtn.place(x=35, y=256)

    label = Label(FrameLog, text="Sudah Punya Akun?", fg="black", bg="white", font=("Segoe UI", 9))
    label.place(x=35, y=301)
    Login = Button(FrameLog, text="Login", border=0, bg="white", cursor="hand2", fg="blue", command=login)
    Login.place(x=146, y=301)


def dashboard():
    root = Tk()
    root.geometry("1350x700+0+0")
    root.title("InventoryPlus")
    root.attributes('-fullscreen', True)
    #--Judul Aplikasi--
    icon_title = PhotoImage(file="Inventory.png")
    icon_title = icon_title.subsample(8)
    title=Label(root, text="InventoryPlus", compound=LEFT , font=("rockwell", 40 , "bold"), bg="white", fg="#795c32",anchor="w",padx=20)
    title.place(x=0,y=0,relwidth=1, height=70)
    
    def keluar():
        konfirmasi = messagebox.askyesno("Keluar", "Apakah Anda yakin ingin keluar?")
        if konfirmasi == YES:
            root.destroy()
        elif konfirmasi == NO:
            return

    def barcode():
        rootTest = Toplevel()
        rootTest.title('Barcode Generator')
        rootTest.geometry('500x500+500+150')
        # Generate barcode
        selected_item = trvTabel.selection()[0]
        barang = str(trvTabel.item(selected_item)['values'][1])
        cursor.execute(f"SELECT `nomor_barang` FROM databarang WHERE NamaBarang = '{barang}'")
        results = cursor.fetchone()

        barcode = EAN13(str(results[0]), writer=ImageWriter())

        # Save barcode image
        barcode.save('barcode')

        # Load barcode image
        barcode_image = PILImage.open("barcode.png")

        # Display barcode image
        barcode_photo = ImageTk.PhotoImage(barcode_image)
        labelTest = Label(rootTest, image=barcode_photo)
        labelTest.image = barcode_photo
        labelTest.place(anchor=CENTER, relx=0.5, rely=0.5)




    def delete():
        if trvTabel.selection():
            konfirmasi = messagebox.askyesno("Hapus", "Apakah Anda yakin ingin menghapus data ini?")
            if konfirmasi == YES:
                selected_item = trvTabel.selection()[0]
                itemId = str(trvTabel.item(selected_item)['values'][1])
                trvTabel.delete(selected_item)
                cursor.execute(f"DELETE FROM databarang WHERE `jumlah` = '{itemId}' ")
                database.commit()
                messagebox.showinfo("Berhasil", "Barang Berhasil Dihapus")
            elif konfirmasi == NO:
                return

    def refreshTable():
        for data in read():
            trvTabel.insert(parent='', index='end', iid=data, values=(data), tag="orow")
            trvTabel.tag_configure('orow', background="#EEEEEE")

    def read():
        cursor.execute(f"SELECT `nomor_barang`, `NamaBarang`, `Jumlah`, `HargaBeli`, `HargaJual` FROM databarang ORDER BY `id` DESC")
        results = cursor.fetchall()
        database.commit()
        return results
    
    ButtonLogout=Button(root,text="Logout", font=("rockwell",15,"bold" ),bg="#795c32", fg="white", cursor="hand2", command= keluar)
    ButtonLogout.place(x=1425, y=12,)


    date = dt.datetime.now()
    formatted_time = time.strftime("%H:%M:%S %p")
    label_clock=Label(root,text=f"Welcome to InventoryPlus\t\t Date: {date: %d-%B-%Y}\t\t {formatted_time}",compound=LEFT,font=("rockwell",15,"bold"),bg="#795c32",fg="white")
    label_clock.place(x=0,y=70,relwidth=1,height=30)

    ButtonPlus=Button(root,text="+",font=("rockwell",20,"bold"),bg="#795c32",fg="white",cursor="hand2", command=lambda: PenambahanBarang())
    ButtonPlus.place(x=1460,y=780)

    # UI Refresh
    ButtonBarangMasuk=Button(root,text="Refresh Data", font=("rockwell",20, "bold"),bg="#795c32",fg="white",cursor="hand2",padx=25,pady=30,command= refreshTable)
    ButtonBarangMasuk.place(x=65,y=180)
    # UI Hapus Barang
    ButtonHapusBarang=Button(root,text="Hapus Barang", font=("rockwell",20, "bold"),bg="#795c32",fg="white",cursor="hand2",padx=18,pady=30, command= delete)
    ButtonHapusBarang.place(x=65,y=420)
    # UI Generate Barcode
    ButtonPencarianBarang=Button(root,text="Generate Barcode", font=("rockwell",20, "bold"),bg="#795c32",fg="white",cursor="hand2",padx=2,pady=30,width=14, command= barcode)
    ButtonPencarianBarang.place(x=65,y=660)
    trvTabel = ttk.Treeview(root, columns=(1, 2, 3, 4, 5), show="headings", height="4")
    trvTabel.place(relx=0.55, y=150, anchor="n", width=1070, height=645)

    # Set header kolom
    trvTabel.heading(1, text="No Barang", anchor=CENTER)
    trvTabel.heading(2, text="Nama Barang", anchor=CENTER)
    trvTabel.heading(3, text="Jumlah", anchor=CENTER)
    trvTabel.heading(4, text="Harga Beli", anchor=CENTER)
    trvTabel.heading(5, text="Harga Jual", anchor=CENTER)
    
    # Set kolom agar isi data rata tengah
    trvTabel.column(1, anchor=CENTER)
    trvTabel.column(2, anchor=CENTER)
    trvTabel.column(3, anchor=CENTER)
    trvTabel.column(4, anchor=CENTER)
    trvTabel.column(5, anchor=CENTER)
    


    
    refreshTable()
    root.mainloop()
    
    

def PenambahanBarang():
    top = Toplevel()
    top.title("Tabel di Tkinter")
    top.geometry("+1000+500")
    
    def insert_data():
        IdItem = string.digits
        length = 12
        NomorBarang = "".join(random.choice(IdItem)for i in range(length))
        bismillah = NomorBarang


        cursor.execute("INSERT INTO databarang (nomor_barang, NamaBarang, Jumlah, HargaBeli, HargaJual) VALUES(%s, %s, %s, %s, %s)", (bismillah, entry_name.get(), entry_jumlah.get(), entryHargaBeli.get(), entryHargaJual.get()))
        database.commit()
        top.destroy()
    

    label_name = Label(top, text='Nama Barang:')
    label_jumlah = Label(top, text='Jumlah:')
    labelHargaBeli = Label(top, text='Harga Beli:')
    label_HargaJual = Label(top, text='Harga Jual:')

    entry_name = Entry(top)
    entry_jumlah = Entry(top)
    entryHargaBeli = Entry(top)
    entryHargaJual = Entry(top)

    button_insert = Button(top, text='Tambahkan Data', command=insert_data)

    label_name.grid(row=1, column=0, sticky='e')
    label_jumlah.grid(row=2, column=0, sticky='e')
    labelHargaBeli.grid(row=3, column=0, sticky='e')
    label_HargaJual.grid(row=4, column=0, sticky='e')


    entry_name.grid(row=1, column=1)
    entry_jumlah.grid(row=2, column=1)
    entryHargaBeli.grid(row=3, column=1)
    entryHargaJual.grid(row=4, column=1)


    button_insert.grid(row=5, column=0, columnspan=2)

    top.columnconfigure(0, weight=1)
    top.rowconfigure(0, weight=1)
    top.mainloop()


login()
root.mainloop()
