from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from tkinter import PhotoImage
from PIL import Image, ImageTk
import mysql.connector
import re
import datetime as dt
import time
from connection import cursor, database  # Pastikan modul connection terdefinisi

class IMS():
    #nama aplikasi
    def __init__(self,root):
        self.root=root
        self.root.geometry("1350x700+0+0")
        self.root.title("InventoryPlus")
        root.attributes('-fullscreen', True)

        #--Judul Aplikasi--
        self.icon_title = PhotoImage(file="Inventory.png")
        self.icon_title = self.icon_title.subsample(8)
        title=Label(self.root, text="InventoryPlus", image=self.icon_title, compound=LEFT , font=("rockwell", 40 , "bold"), bg="white", fg="#795c32",anchor="w",padx=20).place(x=0,y=0,relwidth=1, height=70)
        
        #--Tombol Logout--
        ButtonLogout=Button(self.root,text="Logout", font=("rockwell",15,"bold" ),bg="#795c32", fg="white", cursor="hand2").place(x=1425, y=12,)

        #--CLOCK--
        date = dt.datetime.now()
        formatted_time = time.strftime("%H:%M:%S %p")
        self.label_clock=Label(self.root,text=f"Welcome to InventoryPlus\t\t Date: {date: %d-%B-%Y}\t\t {formatted_time}",compound=LEFT,font=("rockwell",15,"bold"),bg="#795c32",fg="white")
        self.label_clock.place(x=0,y=70,relwidth=1,height=30)

        #--Tombol Plus--
        ButtonPlus=Button(self.root,text="+",font=("rockwell",20,"bold"),bg="#795c32",fg="white",cursor="hand2", command=self.PenambahanBarang)
        ButtonPlus.place(x=1460,y=780)
        
        # UI Stock Barang
        # self.icon_ButtonStockBarang = PhotoImage(file="gradasi.png")
        # self.icon_ButtonStockBarang = self.icon_ButtonStockBarang.subsample(15)
        ButtonStockBarang=Button(self.root,text="Stock Barang", font=("rockwell",20, "bold"),bg="#795c32",fg="white",cursor="hand2",padx=25,pady=30).place(x=65,y=150)
        
        # UI Barang Masuk
        ButtonBarangMasuk=Button(self.root,text="Barang Masuk", font=("rockwell",20, "bold"),bg="#795c32",fg="white",cursor="hand2",padx=14,pady=30).place(x=65,y=325)

        # UI Barang Keluar
        ButtonBarangKeluar=Button(self.root,text="Barang Keluar", font=("rockwell",20, "bold"),bg="#795c32",fg="white",cursor="hand2",padx=14,pady=30).place(x=65,y=500)

        # UI Request Barang
        ButtonRequestBarang=Button(self.root,text="Request Barang", font=("rockwell",20, "bold"),bg="#795c32",fg="white",cursor="hand2",padx=5,pady=30).place(x=65,y=675)

        # Tambahkan atribut trvTabel
        self.trvTabel = ttk.Treeview(self.root, columns=(1, 2, 3, 4), show="headings", height="5")
        self.trvTabel.place(x=370, y=150, width=1070,height=645)

        # Set header kolom
        self.trvTabel.heading(1, text="Nama Barang", anchor=CENTER)
        self.trvTabel.heading(2, text="Jumlah", anchor=CENTER)
        self.trvTabel.heading(3, text="Harga Beli", anchor=CENTER)
        self.trvTabel.heading(4, text="Harga Jual", anchor=CENTER)

        # buat statusbar
        lblStatus = Label(self.root, 
                text="Don't Forget follow my Instagram account @rizkiiaaz", bd=0, relief=SUNKEN)
        lblStatus.pack(side=BOTTOM, fill=X)

    def PenambahanBarang(self):
        top = Toplevel(self.root)
        top.title("Tabel di Tkinter")
        top.geometry("+1000+500")
        top.resizable(False, False)
        def insert_data():
            data = [entry_name.get(), entry_jumlah.get(), entryHargaBeli.get(), entryHargaJual.get()]
            self.trvTabel.insert('', 'end', values=data)
            for i in range(1,5):   
                self.trvTabel.column(column=f"{i}",anchor=CENTER)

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

class LoginRegisterApp:
    def __init__(self, root):
        self.root = root
        self.FrameLog = Frame(root, width=400, height=400, bg='white')
        root.geometry('950x600+300+50')
        root.configure(bg='#fff')
        root.resizable(False, False)
        self.login()

    def register(self):
        self.FrameLog.destroy()
        self.root.title('Daftar')
        self.root.geometry('950x600+300+50')
        self.root.configure(bg='#fff')
        self.root.resizable(False, False)

        self.FrameLog = Frame(self.root, width=400, height=400, bg='white')
        self.FrameLog.place(x=480, y=70)

        heading = Label(self.FrameLog, text="Daftar", fg="#57a1f8", bg="white", font=("Segoe UI", 23, "bold"))
        heading.place(x=125, y=5)

        def Algoritma():
            if not re.match(r"[^@]+@[^@]+\.[^@]+", Email.get()):
                messagebox.showerror("Error", "Email tidak valid")
                return False
            
            if pw.get() != KonfirmPw.get():
                messagebox.showerror("error", "Konfirmasi password dan password berbeda")
                return False
            
            try:
                if len(pw.get()) < 8 or not re.search("[a-z]", pw.get()) or not re.search("[A-Z]", pw.get()) or not re.search("[0-9]", pw.get()):
                    kesekianKalinya()
                    return False

                cursor.execute("INSERT INTO USER(username, email, password) VALUES(%s, %s, %s)", (user.get(), Email.get(), pw.get()))
                messagebox.showinfo("Sukses", "Pendaftaran Berhasil Dilakukan")
                database.commit()
                self.FrameLog.destroy()
                self.login()
            except Exception as e:
                kesekianKalinya()
                print(e)
                return False
            
        def kesekianKalinya():
            messagebox.showerror("Error", "Password tidak memenuhi ketentuan yang ada")

        def on_enter(e):
            Email.delete(0, "end")

        def on_leave(e):
            name = Email.get()
            if name == "":
                Email.insert(0, "Email")
        Email = Entry(self.FrameLog, width=25, fg="black", border=0, bg="white", font=("Segoe UI", 11))
        Email.place(x=40, y=75)
        Email.insert(0, "Email")
        Frame(self.FrameLog, width=295, height=2, bg="black").place(x=25, y=107)
        Email.bind("<FocusIn>", on_enter)
        Email.bind("<FocusOut>", on_leave)

        def on_enter(e):
            user.delete(0, "end")

        def on_leave(e):
            name = user.get()
            if name == "":
                user.insert(0, "Username")
        user = Entry(self.FrameLog, width=25, fg="black", border=0, bg="white", font=("Segoe UI", 11))
        user.place(x=40, y=142)
        user.insert(0, "Username")
        Frame(self.FrameLog, width=295, height=2, bg="black").place(x=25, y=177)
        user.bind("<FocusIn>", on_enter)
        user.bind("<FocusOut>", on_leave)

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

        pw = Entry(self.FrameLog, width=25, fg="black", border=0, bg="white", font=("Segoe UI", 11))
        pw.place(x=40, y=206)
        pw.insert(0, "Password")
        Frame(self.FrameLog, width=295, height=2, bg="black").place(x=25, y=241)
        pw.bind("<FocusIn>", on_enter)
        pw.bind("<FocusOut>", on_leave)

        pwBttn = Button(self.FrameLog, text="Show Password", border=0, bg="white", cursor="hand2", fg="blue")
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

        def show_password(event):
            KonfirmPw.config(show="")

        def hide_password(event):
            KonfirmPw.config(show="*")

        KonfirmPw = Entry(self.FrameLog, width=25, fg="black", border=0, bg="white", font=("Segoe UI", 11))
        KonfirmPw.place(x=40, y=270)
        KonfirmPw.insert(0, "Konfirmasi Password")
        Frame(self.FrameLog, width=295, height=2, bg="black").place(x=25, y=305)
        KonfirmPw.bind("<FocusIn>", on_enter)
        KonfirmPw.bind("<FocusOut>", on_leave)

        KonfirmPwBttn = Button(self.FrameLog, text="Show Password", border=0, bg="white", cursor="hand2", fg="blue")
        KonfirmPwBttn.place(x=300, y=270)

        KonfirmPwBttn.bind('<ButtonPress>', show_password)
        KonfirmPwBttn.bind('<ButtonRelease>', hide_password)

        registerButton = Button(self.FrameLog, width=39, pady=7, text="Daftar", bg="#57a1f8", fg="white", border=0,
                                cursor="hand2", command=Algoritma)
        registerButton.place(x=35, y=320)

        label = Label(self.FrameLog, text="Sudah Punya Akun?", fg="black", bg="white", font=("Segoe UI", 9))
        label.place(x=35, y=365)
        Login = Button(self.FrameLog, text="Login", border=0, bg="white", cursor="hand2", fg="blue", command=self.login)
        Login.place(x=146, y=365)

    def login(self):
        self.root.title('login')
        self.root.geometry('950x600+300+50')
        self.root.configure(bg='#fff')
        self.root.resizable(False, False)

        # logo Kelompok
        logo = Image.open("Logo Utama Biru.jpg")
        resized_img = logo.resize((400,400))
        img = ImageTk.PhotoImage(resized_img)
        Label(root,image=img, bg= "white").place(x=50, y=50)

        self.FrameLog = Frame(self.root, width=700, height=700, bg='white')
        self.FrameLog.place(x=480, y=70)

        heading = Label(self.FrameLog, text="Login", fg="#57a1f8", bg="white", font=("Segoe UI", 23, "bold"))
        heading.place(x=125, y=5)

        def membacaData():
            cursor.execute(f"SELECT id FROM user WHERE username='{user.get()}' AND password = '{pw.get()}'")
            result = cursor.fetchone()
            if result:
                messagebox.showinfo("sukses", "Login berhasil")
                app.FrameLog.destroy()
                IMS(root)

            else:
                messagebox.showerror("gagal", "Username atau Password salah")

        def on_enter(e):
            user.delete(0, "end")

        def on_leave(e):
            name = user.get()
            if name == "":
                user.insert(0, "Username")
        user = Entry(self.FrameLog, width=25, fg="black", border=0, bg="white", font=("Segoe UI", 11))
        user.place(x=40, y=75)
        user.insert(0, "Username")
        Frame(self.FrameLog, width=295, height=2, bg="black").place(x=25, y=107)
        user.bind("<FocusIn>", on_enter)
        user.bind("<FocusOut>", on_leave)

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

        pw = Entry(self.FrameLog, width=25, fg="black", border=0, bg="white", font=("Segoe UI", 11))
        pw.place(x=40, y=142)
        pw.insert(0, "Password")
        Frame(self.FrameLog, width=295, height=2, bg="black").place(x=25, y=177)
        pw.bind("<FocusIn>", on_enter)
        pw.bind("<FocusOut>", on_leave)

        pwBttn = Button(self.FrameLog, text="Show Password", border=0, bg="white", cursor="hand2", fg="blue")
        pwBttn.place(x=300, y=142)

        pwBttn.bind('<ButtonPress>', show_password)
        pwBttn.bind('<ButtonRelease>', hide_password)

        loginButton = Button(self.FrameLog, width=39, pady=7, text="Login", bg="#57a1f8", fg="white", border=0, cursor="hand2", command=membacaData)
        loginButton.place(x=35, y=205)

        label = Label(self.FrameLog, text="Belum Punya Akun?", fg="black", bg="white", font=("Segoe UI", 9))
        label.place(x=35, y=260)
        Register = Button(self.FrameLog, text="Daftar", border=0, bg="white", cursor="hand2", fg="blue", command=self.register)
        Register.place(x=146, y=260)

if __name__ == "__main__":
    root = Tk()
    app = LoginRegisterApp(root)
    root.mainloop()