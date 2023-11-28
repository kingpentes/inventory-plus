import tkinter as tk
from tkinter import Entry, Button, Label, Frame, simpledialog, messagebox
import base64
import os
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
import pyotp

root = tk.Tk()
root.title("OTP Sender")

FrameLog = Frame(root, width=400, height=400, bg='white')
FrameLog.pack(pady=50)

heading = Label(FrameLog, text="Masukkan Email", fg="#57a1f8", bg="white", font=("Segoe UI", 18, "bold"))
heading.place(x=80, y=10)

# user input email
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
email.bind("<FocusIn>", on_enter)
email.bind("<FocusOut>", on_leave)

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

    # Verif Email
    input_code = simpledialog.askstring("Verifikasi", "Masukkan Kode OTP yang telah diberikan:")
    if input_code == kodeOtp:
        messagebox.showinfo("Sukses", "Verifikasi berhasil, silahkan ubah password Anda.")
    else:
        messagebox.showerror("Error", "Verifikasi gagal, sepertinya ada kesalahan.")

# tombol Kirim OTP
Button(FrameLog, width=39, pady=7, text="Kirim OTP", bg="#57a1f8", fg="white", border=0, cursor="hand2", command=pengiriman_otp).place(x=35, y=150)

root.mainloop()
