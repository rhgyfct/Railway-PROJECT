from datetime import date, datetime
from tkinter.ttk import Combobox, Treeview
import tkinter.font as tkFont
from PIL import ImageTk
import PIL.Image
from tkinter import messagebox, ttk
from tkinter import ttk
from tkinter import *
from tkcalendar import DateEntry
import random
import os


# Sqlite3 Import: Helps to connect the database in sql to connect to the project
import sqlite3
mydb = sqlite3.connect("Railway.db")
mycursor = mydb.cursor()

# Tkinter initialization

window = Tk()  # Main window of the app
# Setting window sizes
window.rowconfigure(0, weight=1)
window.columnconfigure(0, weight=1)
window.state('zoomed')
window.resizable(0, 0)
# Setting the title of the window
window.title('Login and Registration Page')

# Icon which is displayed at the left hand side of the top bar of the window
icon = PhotoImage(file='images/pic-icon.png')
window.iconphoto(True, icon)

# The two frames which has to be initialised at every run
LoginPage = Frame(window)
RegistrationPage = Frame(window)

# Positioning the two frames
for frame in (LoginPage, RegistrationPage):
    frame.grid(row=0, column=0, sticky='nsew')

# Function which just raises the current frame from the other


def show_frame(frame):
    frame.tkraise()


# Default frame to shwo is loginpage: Change `LoginPage` to `RegistrationPage` if you want to show register page as the default page
show_frame(LoginPage)


# ========== DATABASE VARIABLES ============
Email = StringVar()
FullName = StringVar()
Password = StringVar()
ConfirmPassword = StringVar()
q_entry = StringVar()
# ==================== LOGIN PAGE =====================================================================================

design_frame1 = Listbox(LoginPage, bg='#0c71b9', width=115,
                        height=50, highlightthickness=0, borderwidth=0)
design_frame1.place(x=0, y=0)

design_frame2 = Listbox(LoginPage, bg='#1e85d0', width=115,
                        height=50, highlightthickness=0, borderwidth=0)
design_frame2.place(x=676, y=0)

design_frame3 = Listbox(LoginPage, bg='#1e85d0', width=100,
                        height=33, highlightthickness=0, borderwidth=0)
design_frame3.place(x=75, y=106)

design_frame4 = Listbox(LoginPage, bg='#f8f8f8', width=100,
                        height=33, highlightthickness=0, borderwidth=0)
design_frame4.place(x=676, y=106)

# ====== Email ====================
email_entry1 = Entry(design_frame4, fg="#a7a7a7", font=("yu gothic ui semibold", 12), highlightthickness=2,
                     textvariable=Email)
email_entry1.place(x=134, y=170, width=256, height=34)
email_entry1.config(highlightbackground="black", highlightcolor="black")
email_label = Label(design_frame4, text='• Email account',
                    fg="#89898b", bg='#f8f8f8', font=("yu gothic ui", 11, 'bold'))
email_label.place(x=130, y=140)

# ==== Password ==================
password_entry1 = Entry(design_frame4, fg="#a7a7a7", font=("yu gothic ui semibold", 12), show='•', highlightthickness=2,
                        textvariable=Password)
password_entry1.place(x=134, y=250, width=256, height=34)
password_entry1.config(highlightbackground="black", highlightcolor="black")
password_label = Label(design_frame4, text='• Password',
                       fg="#89898b", bg='#f8f8f8', font=("yu gothic ui", 11, 'bold'))
password_label.place(x=130, y=220)


# function for show and hide password
def password_command():
    if password_entry1.cget('show') == '•':
        password_entry1.config(show='')
    else:
        password_entry1.config(show='•')


# ====== checkbutton ==============
checkButton = Checkbutton(design_frame4, bg='#f8f8f8',
                          command=password_command, text='show password')
checkButton.place(x=140, y=288)

# ========= Buttons ===============
SignUp_button = Button(LoginPage, text='Sign up', font=("yu gothic ui bold", 12), bg='#f8f8f8', fg="#89898b",
                       command=lambda: show_frame(RegistrationPage), borderwidth=0, activebackground='#1b87d2', cursor='hand2')
SignUp_button.place(x=1100, y=165)

# ===== Welcome Label ==============
welcome_label = Label(design_frame4, text='Welcome',
                      font=('Arial', 20, 'bold'), bg='#f8f8f8')
welcome_label.place(x=130, y=15)

# ======= top Login Button =========
login_button = Button(LoginPage, text='Login', font=("yu gothic ui bold", 12), bg='#f8f8f8', fg="#89898b",
                      borderwidth=0, activebackground='#1b87d2', cursor='hand2')
login_button.place(x=845, y=165)

login_line = Canvas(LoginPage, width=60, height=5, bg='#1b87d2')
login_line.place(x=840, y=203)

# ==== LOGIN  down button ============
loginBtn1 = Button(design_frame4, fg='#f8f8f8', text='Login...', bg='#1b87d2', font=("yu gothic ui bold", 15),
                   cursor='hand2', activebackground='#1b87d2', command=lambda: login())
loginBtn1.place(x=133, y=340, width=256, height=50)

loginBtn1 = Button(design_frame4, fg='#f8f8f8', text='Forgot password?', bg='#1b87d2', font=("yu gothic ui bold", 15),
                   cursor='hand2', activebackground='#1b87d2', command=lambda: forgot_password())
loginBtn1.place(x=133, y=400, width=256, height=50)

# ================== ICONS =================

# ===== ===============Email icon =========
email_icon = PIL.Image.open('images/email-icon.png')
photo = ImageTk.PhotoImage(email_icon)
emailIcon_label = Label(design_frame4, image=photo, bg='#f8f8f8')
emailIcon_label.image = photo
emailIcon_label.place(x=105, y=174)

# ===== password icon =========
password_icon = PIL.Image.open('images/pass-icon.png')
photo = ImageTk.PhotoImage(password_icon)
password_icon_label = Label(design_frame4, image=photo, bg='#f8f8f8')
password_icon_label.image = photo
password_icon_label.place(x=105, y=254)

# ===== picture icon =========
picture_icon = PIL.Image.open('images/pic-icon.png')
photo = ImageTk.PhotoImage(picture_icon)
picture_icon_label = Label(design_frame4, image=photo, bg='#f8f8f8')
picture_icon_label.image = photo
picture_icon_label.place(x=260, y=5)

# ===== Left Side Picture ============
side_image = PIL.Image.open('images/Indian_Railways.png')
side_image = side_image.resize((500, 500))
photo = ImageTk.PhotoImage(side_image)
side_image_label = Label(design_frame3, image=photo, bg='#1e85d0')
side_image_label.image = photo
side_image_label.place(x=50, y=10)

# ======================= LOGIN LOGIC ================================


def login():
    sql = "SELECT * FROM user_accounts WHERE `email` = ? and `password` = ? "
    val = (email_entry1.get(), password_entry1.get())
    mycursor.execute(sql, val)
    result = mycursor.fetchone()
    if result:
        main(result[1])
        # window.destroy()
        # Account(result[1])
    else:
        messagebox.showerror(
            "Failed", "Wrong Login details, please try again.")

# ======================= FORGOT PASSWORD LOGIC ================================


def forgot_password():

    def validate_user():
        if not (name.get() == '' or email.get() == ''):
            nonlocal answer
            val = (email.get(), name.get())
            sql = "SELECT `question`, `answer` FROM user_accounts WHERE email = ? AND name = ?"
            mycursor.execute(sql, val)
            result = mycursor.fetchone()
            if result:
                q_entry, answer = result[0], result[1]
                print(q_entry, answer)
                q_label.place(x=350, y=0)
                q_label.config(text="• "+q_entry)
                ans_entry.place(x=350, y=30, width=256, height=34)
                confirm_btn.place(x=350, y=260, width=256, height=50)
                email_entry2.config(state=DISABLED)
                name_entry.config(state=DISABLED)
                validate_btn.config(state=DISABLED)
            else:
                messagebox.showinfo('Fail', 'No record found', parent=win)
        else:
            messagebox.showerror(
                'Error!', 'Required fields cannot be empty.', parent=win)

    def change_pwd():
        if not (pwd.get() == '' or re_pwd.get() == ''):
            if pwd.get() == re_pwd.get():
                q = messagebox.askquestion(
                    'Confirm', 'Do you want to change password?', parent=win)
                if q == 'yes':
                    sql = "UPDATE user_accounts SET password = ? where email = ?"
                    val = (pwd.get(), email.get())
                    print(val)
                    mycursor.execute(sql, val)
                    mydb.commit()
                    messagebox.showinfo(
                        "Success", "Password changed successfully", parent=win)
                    win.destroy()
                else:
                    return
            else:
                messagebox.showerror(
                    'Error!', "Password and Confirm Password does not match", parent=win)
        else:
            messagebox.showerror(
                'Error!', "Required fields cannot be empty.", parent=win)

    def check_answer():
        if not a_entry.get() == "":
            if a_entry.get() == answer:
                confirm_btn.config(text='Change Password',
                                   command=lambda: change_pwd())
                new_pass_lbl.place(x=350, y=80)
                new_pass_entry.place(x=350, y=110, width=256, height=34)
                re_pass_lbl.place(x=350, y=160)
                re_pass_entry.place(x=350, y=190, width=256, height=34)
                ans_entry.config(state=DISABLED)
            else:
                messagebox.showerror(
                    "Error!", "Answer does not match", parent=win)
        else:
            messagebox.showerror(
                "Error!", "Answer field cannot be empty", parent=win)

    win = Toplevel()
    window_width = 700
    window_height = 350
    screen_width = win.winfo_screenwidth()
    screen_height = win.winfo_screenheight()
    position_top = int(screen_height / 4 - window_height / 4)
    position_right = int(screen_width / 2 - window_width / 2)
    win.geometry(
        f'{window_width}x{window_height}+{position_right}+{position_top}')
    win.title('Forgot Password')
    # win.iconbitmap('aa.ico')
    win.configure(background='#4fa8da')
    win.resizable(0, 0)

    # Variables
    email = StringVar()
    name = StringVar()
    password = StringVar()
    answer = ""
    show_msg = ""
    a_entry = StringVar()
    pwd = StringVar()
    re_pwd = StringVar()
    # ====== Email ====================
    email_entry2 = Entry(win, fg="#a7a7a7", font=(
        "yu gothic ui semibold", 12), highlightthickness=2, textvariable=email)
    email_entry2.place(x=40, y=30, width=256, height=34)
    email_entry2.config(highlightbackground="black", highlightcolor="black")
    email_label2 = Label(win, text='• Email account', fg="#21282c", bg='#4fa8da',
                         font=("yu gothic ui", 11, 'bold'))
    email_label2.place(x=40, y=0)

    # ====  New Password ==================
    name_entry = Entry(win, fg="#a7a7a7", font=(
        "yu gothic ui semibold", 12), highlightthickness=2, textvariable=name)
    name_entry.place(x=40, y=110, width=256, height=34)
    name_entry.config(
        highlightbackground="black", highlightcolor="black")
    name_entry_label = Label(win, text='• Full Name', fg="#21282c",
                             bg='#4fa8da', font=("yu gothic ui", 11, 'bold'))
    name_entry_label.place(x=40, y=80)

    msg = Label(win, text=show_msg, fg="#21282c", bg='#4fa8da',
                font=("yu gothic ui", 11, 'bold'))
    msg.place(x=40, y=160)

    # ======= Update password Button ============
    validate_btn = Button(win, fg='#f8f8f8', text='Validate', bg='#1b87d2', font=("yu gothic ui bold", 14),
                          cursor='hand2', activebackground='#1b87d2', command=lambda: validate_user())
    validate_btn.place(x=40, y=260, width=256, height=50)

    q_label = Label(win, text="• ", fg="#21282c", bg='#4fa8da',
                    font=("yu gothic ui", 11, 'bold'))

    ans_entry = Entry(win, fg="#a7a7a7", font=(
        "yu gothic ui semibold", 12), highlightthickness=2, textvariable=a_entry)

    confirm_btn = Button(win, fg='#f8f8f8', text='Submit', bg='#1b87d2', font=("yu gothic ui bold", 14),
                         cursor='hand2', activebackground='#1b87d2', command=lambda: check_answer())

    # =========================NEW PASSWORD INPUT=========================================

    new_pass_lbl = Label(win, text="• New Password", fg="#21282c",
                         bg='#4fa8da', font=("yu gothic ui", 11, 'bold'))

    new_pass_entry = Entry(win, fg="#a7a7a7", font=(
        "yu gothic ui semibold", 12), highlightthickness=2, textvariable=pwd, show="*")

    re_pass_lbl = Label(win, text='• Confirm New Password',
                        fg="#21282c", bg='#4fa8da', font=("yu gothic ui", 11, 'bold'))

    re_pass_entry = Entry(win, fg="#a7a7a7", font=(
        "yu gothic ui semibold", 12), highlightthickness=2, textvariable=re_pwd, show="*")


# ==================== REGISTRATION PAGE ==============================================================================
design_frame5 = Listbox(RegistrationPage, bg='#0c71b9',
                        width=115, height=50, highlightthickness=0, borderwidth=0)
design_frame5.place(x=0, y=0)

design_frame6 = Listbox(RegistrationPage, bg='#1e85d0',
                        width=115, height=50, highlightthickness=0, borderwidth=0)
design_frame6.place(x=676, y=0)

design_frame7 = Listbox(RegistrationPage, bg='#1e85d0',
                        width=100, height=33, highlightthickness=0, borderwidth=0)
design_frame7.place(x=75, y=106)

design_frame8 = Listbox(RegistrationPage, bg='#f8f8f8',
                        width=100, height=33, highlightthickness=0, borderwidth=0)
design_frame8.place(x=676, y=106)

# ==== Full Name =======
name_entry = Entry(design_frame8, fg="#a7a7a7", font=("yu gothic ui semibold", 12), highlightthickness=2,
                   textvariable=FullName)
name_entry.place(x=244, y=130, width=286, height=34)
name_entry.config(highlightbackground="black", highlightcolor="black")
name_label = Label(design_frame8, text='•Full Name', fg="#89898b",
                   bg='#f8f8f8', font=("yu gothic ui", 11, 'bold'))
name_label.place(x=240, y=100)

# ======= Email ===========
email_entry = Entry(design_frame8, fg="#a7a7a7", font=("yu gothic ui semibold", 12), highlightthickness=2,
                    textvariable=Email)
email_entry.place(x=244, y=200, width=286, height=34)
email_entry.config(highlightbackground="black", highlightcolor="black")
email_label = Label(design_frame8, text='•Email', fg="#89898b",
                    bg='#f8f8f8', font=("yu gothic ui", 11, 'bold'))
email_label.place(x=240, y=170)

# ====== Password =========
password_entry = Entry(design_frame8, fg="#a7a7a7", font=("yu gothic ui semibold", 12), show='•', highlightthickness=2,
                       textvariable=Password)
password_entry.place(x=244, y=265, width=286, height=34)
password_entry.config(highlightbackground="black", highlightcolor="black")
password_label = Label(design_frame8, text='• Password', fg="#89898b", bg='#f8f8f8',
                       font=("yu gothic ui", 11, 'bold'))
password_label.place(x=240, y=235)

# =======================SHOWS AND HIDES THE PASSWORD ON CLICKING THE CHECKBOX================================================


def password_command2():
    if password_entry.cget('show') != '•':
        password_entry.config(show='•')
    else:
        password_entry.config(show='')


checkButton = Checkbutton(design_frame8, bg='#f8f8f8',
                          command=password_command2, text='show password')
checkButton.place(x=250, y=300)

# ===== Security Question icon =========
s_question = Label(RegistrationPage, text="•Security Question", fg="#89898b",
                   bg='#f8f8f8', font=("yu gothic ui", 13, 'bold')).place(x=915, y=495)
menu = ["What is your favourite food?", "Who is your favourite Actor/Actress?",
        "What is your favourite Colour?", "Who is your Role model?"]
e_question = OptionMenu(RegistrationPage, q_entry, *menu)
e_question.place(x=1070, y=495)
q_entry.set("What is your favourite food")
a_entry = Entry(RegistrationPage,  fg="#a7a7a7", font=(
    "yu gothic ui semibold", 12), highlightthickness=2)
a_entry.place(x=920, y=535, width=286, height=34)
a_entry.config(highlightbackground="black", highlightcolor="black")

# ====== Confirm Password =============
confirmPassword_entry = Entry(design_frame8, fg="#a7a7a7", font=("yu gothic ui semibold", 12), highlightthickness=2,
                              textvariable=ConfirmPassword)
confirmPassword_entry.place(x=244, y=350, width=286, height=34)
confirmPassword_entry.config(
    highlightbackground="black", highlightcolor="black")
confirmPassword_label = Label(design_frame8, text='• Confirm Password', fg="#89898b", bg='#f8f8f8',
                              font=("yu gothic ui", 11, 'bold'))
confirmPassword_label.place(x=240, y=325)

# ========= Buttons ====================
SignUp_button = Button(RegistrationPage, text='Sign up', font=("yu gothic ui bold", 12), bg='#f8f8f8', fg="#89898b",
                       command=lambda: show_frame(LoginPage), borderwidth=0, activebackground='#1b87d2', cursor='hand2')
SignUp_button.place(x=1100, y=165)

SignUp_line = Canvas(RegistrationPage, width=60, height=5, bg='#1b87d2')
SignUp_line.place(x=1100, y=203)

# ===== Welcome Label ==================
welcome_label = Label(design_frame8, text='Welcome',
                      font=('Arial', 20, 'bold'), bg='#f8f8f8')
welcome_label.place(x=130, y=15)

# ========= Login Button =========
login_button = Button(RegistrationPage, text='Login', font=("yu gothic ui bold", 12), bg='#f8f8f8', fg="#89898b",
                      borderwidth=0, activebackground='#1b87d2', command=lambda: show_frame(LoginPage), cursor='hand2')
login_button.place(x=845, y=165)

# ==== SIGN UP down button ============
signUp2 = Button(design_frame8, fg='#f8f8f8', text='Sign Up', bg='#1b87d2', font=("yu gothic ui bold", 15),
                 cursor='hand2', activebackground='#1b87d2', command=lambda: submit())
signUp2.place(x=245, y=470, width=286, height=50)

# ===== password icon =========
password_icon = PIL.Image.open('images/pass-icon.png')
photo = ImageTk.PhotoImage(password_icon)
password_icon_label = Label(design_frame8, image=photo, bg='#f8f8f8')
password_icon_label.image = photo
password_icon_label.place(x=215, y=265)

# ===== confirm password icon =========
confirmPassword_icon = PIL.Image.open('images/pass-icon.png')
photo = ImageTk.PhotoImage(confirmPassword_icon)
confirmPassword_icon_label = Label(design_frame8, image=photo, bg='#f8f8f8')
confirmPassword_icon_label.image = photo
confirmPassword_icon_label.place(x=215, y=360)

# ===== Email icon =========
email_icon = PIL.Image.open('images/email-icon.png')
photo = ImageTk.PhotoImage(email_icon)
emailIcon_label = Label(design_frame8, image=photo, bg='#f8f8f8')
emailIcon_label.image = photo
emailIcon_label.place(x=215, y=205)

# ===== Full Name icon =========
name_icon = PIL.Image.open('images/name-icon.png')
photo = ImageTk.PhotoImage(name_icon)
nameIcon_label = Label(design_frame8, image=photo, bg='#f8f8f8')
nameIcon_label.image = photo
nameIcon_label.place(x=212, y=133)

# ===== picture icon =========
picture_icon = PIL.Image.open('images/pic-icon.png')
photo = ImageTk.PhotoImage(picture_icon)
picture_icon_label = Label(design_frame8, image=photo, bg='#f8f8f8')
picture_icon_label.image = photo
picture_icon_label.place(x=260, y=5)

# ===== Left Side Picture ============
side_image = PIL.Image.open('images/Indian_Railways.png')
side_image = side_image.resize((500, 500))
photo = ImageTk.PhotoImage(side_image)
side_image_label = Label(design_frame7, image=photo, bg='#1e85d0')
side_image_label.image = photo
side_image_label.place(x=50, y=10)


# =========DATABASE CONNECTION FOR REGISTRATION ======================
def name_valid(name):
    flag = True
    for i in name:
        if i.isalpha() or i.isspace():
            continue
        else:
            flag = False
            break
    return flag 


def submit():
    check_counter = 0
    warn = ""
    if FullName.get() == "" and name_valid(FullName.get()):
        warn = "Full Name can't be empty and should contain only characters and white spaces"
    else:
        check_counter += 1

    if Email.get() == "":
        warn = "Email Field can't be empty"
    else:
        check_counter += 1

    if Password.get() == "":
        warn = "Password can't be empty"
    else:
        check_counter += 1

    if q_entry.get() == "":
        warn = "Security Question can't be empty"
    else:
        check_counter += 1

    if confirmPassword_entry.get() == "":
        warn = "Sorry, can't sign up make sure all fields are complete"
    else:
        check_counter += 1

    if password_entry.get() != confirmPassword_entry.get():
        warn = "Passwords didn't match!"
    else:
        check_counter += 1

    if "@" not in Email.get():
        warn = "Invalid email address"
    else:
        check_counter += 1

    if check_counter == 7:
        try:
            sql = "INSERT INTO `user_accounts` (email, name, password, question, answer) VALUES (?, ?, ?, ?, ?)"
            val = (Email.get(), FullName.get(), Password.get(),
                   q_entry.get(), a_entry.get())
            mycursor.execute(sql, val)
            # print(sql, val)
            mydb.commit()
            messagebox.showinfo("Success", "New account created successfully")
            main(FullName.get())

        except Exception as ep:
            messagebox.showerror('', str(ep)+" here")
    else:
        messagebox.showerror('Error', warn)


# ==========================MAIN BODY===================================

def main(current_user):

# =================LOG OUT FUNCTION===================================
    def logout():
        global FullName, password, ConfirmPassword, q_entry
        mainframe.destroy()
        for frame in (LoginPage, RegistrationPage):
            frame.grid(row=0, column=0, sticky='nsew')
        FullName.set('')
        Email.set('')
        Password.set('')
        ConfirmPassword.set('')
        q_entry.set('')


# ============DELETE THE OLD LOGIN/REGISTER PAGE=======================
    for frame in (LoginPage, RegistrationPage):
        frame.grid_forget()

# ====================MAKE NEW PAGE====================================
    window.title('Home Page')
    mainframe = Frame(window, bg='#1e85d0')
    mainframe.grid(row=0, column=0, sticky='nsew')

# ============================FONT==========================================
    font3 = tkFont.Font(family="yu gothic ui Extra Bold",
                        size=30, weight="bold", underline=1)
    font1 = tkFont.Font(family="yu gothic ui Extra Bold",
                        size=15, weight="bold", underline=0)
    font2 = tkFont.Font(family="yu gothic ui Extra Bold",
                        size=10, weight="bold", underline=0)
    font4 = tkFont.Font(family="yu gothic ui Extra Bold",
                        size=13, weight="bold", underline=0)

# ===============================MAIN LOGO==========================================
    logo = PIL.Image.open('images/Indian_Railways.png')
    logo = logo.resize((150, 150))
    photo = ImageTk.PhotoImage(logo)
    center_image = Label(mainframe, image=photo, bg='#1e85d0')
    center_image.image = photo
    center_image.place(relx=0.5, rely=0.11, anchor='c')
    head_line = Label(mainframe, text='INDIAN RAILWAY',
                      bg='#1e85d0', fg='white', font=font3)
    head_line.place(relx=0.5, rely=0.25, anchor='c')
    title_line = Label(mainframe, text='Lifeline of the Nation',
                       bg='#1e85d0', fg='white', font=font1)
    title_line.place(relx=0.5, rely=0.30, anchor='c')

# ===========================USER LOGO=============================================
    user_icon = PIL.Image.open('images/hyy.png')
    user_icon = user_icon.resize((50, 50))
    photo = ImageTk.PhotoImage(user_icon)
    logo_imgae = Label(mainframe, image=photo, bg='#1e85d0')
    logo_imgae.image = photo
    logo_imgae.place(relx=0.97, rely=0.04, anchor='c')
    Label(mainframe, text=current_user, bg='#1e85d0', fg='white',
          font=font2).place(relx=0.99, rely=0.1, anchor='e')

# ============================LOG OUT BUTTON=======================================
    logout_img = user_icon = PIL.Image.open('images/logout.png')
    logout_img = user_icon.resize((30, 30))
    photo = ImageTk.PhotoImage(logout_img)
    lbtn = Button(mainframe, image=photo, bg='#1e85d0',
                  borderwidth=0, command=logout)
    lbtn.place(relx=0.97, rely=0.14, anchor='c')
    lbtn.image = photo

# ============================CONTENT AREA========================================

    content = Frame(mainframe, width=1100, height=400, bg='#a6c3d8')
    content.place(relx=0.5, rely=0.35, anchor='n')


# =========================FUNCTION TO GO BACK==================================
    def go_back(from_where):
        nonlocal logo
        logo = logo.resize((150, 150))
        photo = ImageTk.PhotoImage(logo)
        center_image.config(image=photo)
        center_image.image = photo
        head_line.place(relx=0.5, rely=0.25, anchor='c')
        title_line.place(relx=0.5, rely=0.30, anchor='c')
        center_image.place(relx=0.5, rely=0.11, anchor='c')
        from_where.place_forget()
        content.place(relx=0.5, rely=0.35, anchor='n')

# ===============================TICKET BOOKING===================================

    def book_ticket(event):
        nonlocal center_image, logo
        content.place_forget()  # erasing the menu


    # Re-sizing the logo imgae
        logo = logo.resize((100, 100))
        photo = ImageTk.PhotoImage(logo)
        center_image.config(image=photo)
        center_image.image = photo

    # Re-positoning the logo and head text
        center_image.place(relx=0.1, rely=0.11, anchor='c')
        head_line.place(relx=0.5, rely=0.1, anchor='c')
        title_line.place(relx=0.5, rely=0.15, anchor='c')

    # ================================BOOKING FRAME======================================================
        booking_page = Frame(mainframe, width=1250, height=550, bg='white')
        booking_page.place(relx=0.5, rely=0.2, anchor='n')

    # ===================================BACK BUTTON==========================================
        back_btn = Button(booking_page, text="\u2190 Back", font=font2,
                          borderwidth=0, bg='white', cursor='hand2', command= lambda: go_back(booking_page))
        back_btn.place(relx=0.01, rely=0.01, anchor='nw')

    # ===================================HEAD LINE============================================
        Label(booking_page, text='Ticket Booking', font=font1,
              fg='black', bg='white').place(relx=0.5, rely=0.03, anchor='c')

    # =========================================VARIABLES=====================================
        pnr = IntVar()
        # ticketno = IntVar()
        avl_trains = []
        # tickets = IntVar()
        train = StringVar()
        trainno = IntVar()
        boarding = StringVar()
        destination = StringVar()
        dt = StringVar()
        clss = StringVar()
        meal = StringVar()
        phone = StringVar()
        coach = StringVar()
        fare = IntVar()
        total = IntVar()
        today = date.today().strftime("%d-%m-%Y")

        nameP1 = StringVar()
        ageP1 = StringVar()
        genderP1 = StringVar()

        nameP2 = StringVar()
        ageP2 = StringVar()
        genderP2 = StringVar()

        nameP3 = StringVar()
        ageP3 = StringVar()
        genderP3 = StringVar()

        nameP4 = StringVar()
        ageP4 = StringVar()
        genderP4 = StringVar()

        nameP5 = StringVar()
        ageP5 = StringVar()
        genderP5 = StringVar()

        nameP6 = StringVar()
        ageP6 = StringVar()
        genderP6 = StringVar()
        pasengers = []
        mealprice = {'No':0, 'Veg: Rs.60/-':60, 'Egg: Rs.80/-':80, 'Non veg: Rs.100/-':100}
        trains = ('Vande Bharat', 'Rajdhani Exp.', 'Jan Shatabdi Exp.', 'Duronto Exp.', 'Garib Rath Exp', 'Humsafar Exp.', 'Tejas Exp.', 'Rajya Rani Exp.', 'Intercity Exp.')

    #=================================RANDOM TRAIN GENERRTOR=================================
        def generate_trains():
            nonlocal avl_trains
            l = random.randrange(1, 5)
            for i in range(l):
                while True:
                    avl = random.choice(trains)
                    if avl not in avl_trains:
                        avl_trains.append(avl)
                        break
                    else:
                        continue
            trainEntry['values'] = avl_trains
        

        def show_available_seats():
            if train.get() != '' and dt.get() != '':
                sql = f"SELECT COUNT(date) from `{train.get()}` where date = '{dt.get()}'; "
                mycursor.execute(sql)
                no = mycursor.fetchone()[0]
                seats.config(text = f'Check available seats: {180 - no}')
            else:
                messagebox.showinfo("Seats", "Please select a trina and a date.")

    #=====================================SET TICKET WINDOW===================================
        def set_ticket_window():
            ticket.config(state = NORMAL)
            ticket.delete('1.0', END)
            ticket.insert(END, '----------------------------------------------------------------------\n')
            ticket.insert(END, f'                   JOURNEY CUM RESERVATOIN TICKET          {date.today().strftime("%d-%m-%Y")}\n                   ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n                           INDIAN RAILWAY\n                          ~~~~~~~~~~~~~~~~\n')
            ticket.config(state=DISABLED)

    # =================================GENERATE PNR AND TICKET NO=============================
        def generate_random():
            pnr.set(random.randrange(1000000000, 9999999999))
            # ticketno.set(random.randrange(10000, 99999))
            trainno.set({'Vande Bharat':20902, 'Rajdhani Exp.':12305 , 'Jan Shatabdi Exp.':12074, 'Duronto Exp.':12281, 'Garib Rath Exp':12882, 'Humsafar Exp.':122833, 'Tejas Exp.':82902, 'Rajya Rani Exp.':18417, 'Intercity Exp.':14315 }[train.get()])
            if clss.get() == '1AC':
                coach.set('A'+str(random.randint(1, 3)))
            elif clss.get() == '2AC':
                coach.set('B'+str(random.randint(1, 3)))
            elif clss.get() == '3AC':
                coach.set('C'+str(random.randint(1, 3)))
            elif clss.get() == 'CC':
                coach.set('D'+str(random.randint(1, 3)))
            elif clss.get() == 'SL':
                coach.set('S'+str(random.randint(1, 3)))

    # ===================================VALIDATE THE INPUT FIELDS======================================

        def validate():
            if boarding.get() == '' :
                messagebox.showerror(
                    'Error', "Please enter valid boarding station")
            elif destination.get() == '' :
                messagebox.showerror(
                    'Error', "Please enter valid destination station")
            elif boarding.get() == destination.get():
                messagebox.showerror("Error", "Boarding and destination stations cannot be same.")
            elif dt.get() == '':
                messagebox.showerror("Error", "Enter valid date of journey")
            elif clss.get() == '':
                messagebox.showerror("Error", "Enter class of berth")
            elif meal.get() == '':
                messagebox.showerror("Error", "Please select type")
            elif len(phone.get()) != 10 or (not phone.get().isdigit()):
                messagebox.showerror(
                    'Error', 'Please enter valid phone number')

            elif nameP1.get() == '' or not name_valid(nameP1.get()):
                messagebox.showerror('Error', 'Please enter a valid pasenger`s name')
            elif nameP1.get() != '' and (ageP1.get() == '' or (not ageP1.get().isdigit()) or int(ageP1.get()) > 100 or genderP1.get() == ''):
                messagebox.showerror(
                    'Error', 'Please enter correct age and gender of Pasenger 1')
            
            elif nameP2.get() != '' and not name_valid(nameP2.get()):
                messagebox.showerror("Error", "Please enter correct name of passenger 2")
            elif nameP2.get() != '' and (ageP2.get() == '' or (not ageP2.get().isdigit()) or int(ageP2.get())>100 or genderP2.get() == ''):
                messagebox.showerror(
                    'Error', 'Please enter correct age and gender of Pasenger 2')
            
            elif nameP3.get() != '' and not name_valid(nameP3.get()):
                messagebox.showerror("Error", "Please enter correct name of passenger 3")
            elif nameP3.get() != '' and (not name_valid(nameP3.get())) and (ageP3.get() == '' or (not ageP3.get().isdigit()) or int(ageP3.get())>100 or genderP3.get() == ''):
                messagebox.showerror(
                    'Error', 'Please enter correct age and gender of Pasenger 3')

            elif nameP4.get() != '' and not name_valid(nameP4.get()):
                messagebox.showerror("Error", "Please enter correct name of passenger 4")
            elif nameP4.get() != '' and (not name_valid(nameP4.get())) and (ageP4.get() == '' or (not ageP4.get().isdigit()) or int(ageP4.get())>100 or genderP4.get() == ''):
                messagebox.showerror(
                    'Error', 'Please enter correct age and gender of Pasenger 4')
            
            elif nameP5.get() != '' and not name_valid(nameP5.get()):
                messagebox.showerror("Error", "Please enter correct name of passenger 5")
            elif nameP5.get() != '' and (not name_valid(nameP5.get())) and (ageP5.get() == '' or (not ageP5.get().isdigit()) or int(ageP5.get())>100 or genderP5.get() == ''):
                messagebox.showerror(
                    'Error', 'Please enter correct age and gender of Pasenger 5')
            
            elif nameP6.get() != '' and not name_valid(nameP6.get()):
                messagebox.showerror("Error", "Please enter correct name of passenger 6")
            elif nameP6.get() != '' and (not name_valid(nameP6.get())) and (ageP6.get() == '' or (not ageP6.get().isdigit()) or int(ageP6.get())>100 or genderP6.get() == ''):
                messagebox.showerror(
                    'Error', 'Please enter correct age and gender of Pasenger 6')
            else:
                write_ticket(ticket)

    # ================function to update the data in the ticket window=============================
        def write_ticket(ticket):
            sql = f"SELECT COUNT(date) from `{train.get()}` where date = '{dt.get()}'; "
            mycursor.execute(sql)
            no = mycursor.fetchone()[0]
            if no < 2:
                nonlocal pasengers
                pasengers = []
                generate_random()
                set_ticket_window()
                ticket.config(state=NORMAL)
                ticket.insert(END, "PNR: %10s   TRAIN NO:  %6s        JOURNEY DATE: %10s\n" % (
                    str(pnr.get()), str(trainno.get()), str(dt.get())))
                ticket.insert(END, "CLASS: %s    FROM: %10s   TO: %10s     \n" % (
                    clss.get(), boarding.get().upper(), destination.get().upper() ))
                ticket.insert(
                    END, "----------------------------------------------------------------------\nSno       Coach      Birth    Seat    Gender       Age\n\n")

                names = [[nameP1, ageP1, genderP1], [nameP2, ageP2, genderP2], [nameP3, ageP3, genderP3], [
                    nameP4, ageP4, genderP4], [nameP5, ageP5, genderP5], [nameP6, ageP6, genderP6]]
                no = 0
                seat = 0
                for i in range(6):
                    if names[i][0].get() != '':
                        birth = ''
                        no += 1
                        if seat == 0:
                            seat = random.randrange(5, 50)
                        else:
                            seat += 1

                        if int(names[i][1].get()) <= 20:
                            birth = random.choice(['UB', 'SU'])
                        elif int(names[i][1].get()) in range(20, 40):
                            birth = 'MB'
                        else:
                            birth = random.choice(['LB', 'SL'])

                        pasengers.append(":".join([names[i][0].get(), str(names[i][1].get()), names[i][2].get(), birth, str(seat)]))
                        ticket.insert(
                            END, f" {no}.         {coach.get()}        {birth}       {seat}        {names[i][2].get()[0]}          {names[i][1].get()}\n")

                for i in range(6 - no+1):
                    ticket.insert(END, '\n')
                fare.set(no * random.randint(300, 600))
                total.set(fare.get()+mealprice[meal.get()])
                ticket.insert(
                    END, f'----------------------------------------------------------------------\nFare: Rs. {fare.get()} + {mealprice[meal.get()]} = {total.get()} only/-              \nBRD AT:  {random.randint(1, 24)}:{random.randint(1, 60)} IST\n                 HAVE A SAFE AND COMFORTABLE JOURNEY')
                book_ticket.config(cursor='hand2', state=NORMAL)
                ticket.config(state=DISABLED)
            else:
                messagebox.showerror("Error", "No seats available.")

    #========================================RESET TICKET WINDOW==========================================
        def reset():
            nonlocal pasengers, avl_trains
            pnr.set(0)
            # ticketno.set(0)
            train.set('')
            # tickets.set(0)
            trainno.set(0)
            boarding.set('')
            destination.set('')
            dt.set('')
            clss.set('')
            meal.set('')
            phone.set('')
            coach.set('')
            avl_trains = []
            fare.set(0)
            total.set(0)
            
            nameP1.set('')
            ageP1.set('')
            genderP1.set('')
            
            nameP2.set('')
            ageP2.set('')
            genderP2.set('')
            
            nameP3.set('')
            ageP3.set('')
            genderP3.set('')
            
            nameP4.set('')
            ageP4.set('')
            genderP4.set('')
            
            nameP5.set('')
            ageP5.set('')
            genderP5.set('')
            
            nameP6.set('')
            ageP6.set('')
            genderP6.set('')
            pasengers = []
            book_ticket.config( state=DISABLED)
            set_ticket_window()
            generate_trains()

    # ========================================BOOK TICKET==================================================
        def booking():
            try:
                sql = "INSERT INTO tickets VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)"
                val = (pnr.get(), trainno.get(), boarding.get(), destination.get(), dt.get(), clss.get(), meal.get(), phone.get(), coach.get(), total.get(), today, ",".join(pasengers))
                mycursor.execute(sql, val)
                sql = f"INSERT INTO `{train.get()}` (date) VALUES (?)"
                val = (dt.get(),)
                mycursor.execute(sql, val)
                mydb.commit()
                messagebox.showinfo("Done", "Ticket booked. Have a comfortable and safe journey.")
                text = ticket.get('1.0', END)
                with open("slip.txt", 'w') as f:
                    f.write(text)
                os.startfile('slip.txt')
                reset()
            except Exception as e:
                messagebox.showerror("Error", e)


    # ===================================DATA ENTRY==========================================
        entry_field = Frame(booking_page, width=600,
                            height=500, bg='#cde5f9', bd=2)
        entry_field.place(relx=0.005, rely=0.99, anchor='sw')

        # ==============================================ROW 1===========================================================
        Label(entry_field, text='Boarding:', width=10,  bg='#cde5f9',
              font=font2).place(relx=0.01, rely=0.04, anchor='nw')
        boardEntry = Combobox(entry_field, textvariable=boarding, width=20)
        boarding.set('Chennai Central')
        boardEntry.place(relx=0.18, rely=0.04, anchor='nw')
        boardEntry['values'] = ('Chennai Central', 'New Delhi ', 'Hawrah Jn.', 'Vijayawada Jn.', 'Sealdah', 'Nagpur Jn.', 'Kharagpur Jn.', 'Prayagraj Jn.', 'Kalayan Jn.', 'Cuttack Jn.')
        boardEntry['state'] = 'readonly'
        boardEntry.current(0)

        Label(entry_field, text='Destination:', width=10,  bg='#cde5f9',
              font=font2).place(relx=0.51, rely=0.04, anchor='nw')
        destinationEntry = Combobox(entry_field, textvariable=destination, width=20)
        destination.set('New Delhi')
        destinationEntry.place(relx=0.68, rely=0.04, anchor='nw')
        destinationEntry['values'] = ('Chennai Central', 'New Delhi ', 'Hawrah Jn.', 'Vijayawada Jn.', 'Sealdah', 'Nagpur Jn.', 'Kharagpur Jn.', 'Prayagraj Jn.', 'Kalayan Jn.', 'Cuttack Jn.')
        destinationEntry['state'] = 'readonly'
        destinationEntry.current(random.randint(2, 5))

        # ==============================================ROW 2==========================================================
        Label(entry_field, text = 'Train', width=10, bg = '#cde5f9', font = font2).place(relx = 0.01, rely=0.12, anchor='nw')
        trainEntry = Combobox(entry_field, textvariable=train, width=20)
        trainEntry.place(relx=0.18, rely=0.12, anchor='nw')
        train.set('')
        trainEntry['values'] = avl_trains
        trainEntry['state'] = 'readonly'
        generate_trains()
        trainEntry.current(0)

        seats = Button(entry_field, text = 'Available seats: ', font = font2, command = show_available_seats)
        seats.place(relx = 0.5, rely = 0.12, anchor = 'nw')


        # ==============================================ROW 3===========================================================
        Label(entry_field, text='Date:', width=10,  bg='#cde5f9',
              font=font2).place(relx=0.01, rely=0.2, anchor='nw')
        DateEntry(entry_field, textvariable=dt, width=20, state='readonly', mindate = datetime.now()).place(
            relx=0.18, rely=0.2, anchor='nw')

        Label(entry_field, text='Class:', width=10,  bg='#cde5f9',
              font=font2).place(relx=0.51, rely=0.2, anchor='nw')
        classEntry = Combobox(entry_field, textvariable=clss, width=20)
        clss.set('1AC')
        classEntry.place(relx=0.68, rely=0.2, anchor='nw')
        classEntry['values'] = ('1AC', '2AC', '3AC', 'SL', 'CC')
        classEntry['state'] = 'readonly'
        classEntry.current(0)

        # ==============================================ROW 4===========================================================
        Label(entry_field, text='Phone:', width=10,  bg='#cde5f9',
              font=font2).place(relx=0.01, rely=0.28, anchor='nw')
        Entry(entry_field, fg="black", textvariable=phone, width=20, font=font2,
              highlightthickness=1,).place(relx=0.18, rely=0.28, anchor='nw')

        Label(entry_field, text='Meal:', width=10,  bg='#cde5f9',
              font=font2).place(relx=0.51, rely=0.28, anchor='nw')
        mealEntry = Combobox(entry_field, textvariable=meal, width=20)
        meal.set('No')
        mealEntry.place(relx=0.68, rely=0.28, anchor='nw')
        mealEntry['values'] = ('No', 'Veg: Rs.60/-', 'Egg: Rs.80/-', 'Non veg: Rs.100/-')
        mealEntry['state'] = 'readonly'
        mealEntry.current(0)

        # ================================================ROW 5===============================================================
        Label(entry_field, text='Pasenger 1:', width=10,  bg='#cde5f9',
              font=font2).place(relx=0.01, rely=0.35, anchor='nw')

        Label(entry_field, text='Name:', width=10,  bg='#cde5f9',
              font=font2).place(relx=0.01, rely=0.40, anchor='nw')
        Entry(entry_field, fg="black", textvariable=nameP1, width=25, font=font2,
              highlightthickness=1,).place(relx=0.15, rely=0.40, anchor='nw')

        Label(entry_field, text='Age:', width=5,  bg='#cde5f9',
              font=font2).place(relx=0.48, rely=0.40, anchor='nw')
        Entry(entry_field, fg="black", textvariable=ageP1, width=5, font=font2,
              highlightthickness=1,).place(relx=0.56, rely=0.40, anchor='nw')

        Label(entry_field, text='Gender:', width=8,  bg='#cde5f9',
              font=font2).place(relx=0.68, rely=0.40, anchor='nw')
        genderEntry = Combobox(entry_field, textvariable=genderP1, width=10)
        genderEntry.place(relx=0.8, rely=0.40, anchor='nw')
        genderEntry['values'] = ('Male', 'Female', 'Other')
        genderEntry['state'] = 'readonly'
        genderEntry.current(0)

        # ================================================ROW 6===============================================================
        Label(entry_field, text='Pasenger 2:', width=10,  bg='#cde5f9',
              font=font2).place(relx=0.01, rely=0.45, anchor='nw')

        Label(entry_field, text='Name:', width=10,  bg='#cde5f9',
              font=font2).place(relx=0.01, rely=0.50, anchor='nw')
        Entry(entry_field, fg="black", textvariable=nameP2, width=25, font=font2,
              highlightthickness=1,).place(relx=0.15, rely=0.50, anchor='nw')

        Label(entry_field, text='Age:', width=5,  bg='#cde5f9',
              font=font2).place(relx=0.48, rely=0.50, anchor='nw')
        Entry(entry_field, fg="black", textvariable=ageP2, width=5, font=font2,
              highlightthickness=1,).place(relx=0.56, rely=0.50, anchor='nw')

        Label(entry_field, text='Gender:', width=8,  bg='#cde5f9',
              font=font2).place(relx=0.68, rely=0.50, anchor='nw')
        genderEntry = Combobox(entry_field, textvariable=genderP2, width=10)
        genderEntry.place(relx=0.8, rely=0.50, anchor='nw')
        genderEntry['values'] = ('Male', 'Female', 'Other')
        genderEntry['state'] = 'readonly'
        genderEntry.current(0)

        # ================================================ROW 7===============================================================
        Label(entry_field, text='Pasenger 3:', width=10,  bg='#cde5f9',
              font=font2).place(relx=0.01, rely=0.55, anchor='nw')

        Label(entry_field, text='Name:', width=10,  bg='#cde5f9',
              font=font2).place(relx=0.01, rely=0.60, anchor='nw')
        Entry(entry_field, textvariable=nameP3, fg="black", width=25, font=font2,
              highlightthickness=1,).place(relx=0.15, rely=0.60, anchor='nw')

        Label(entry_field, text='Age:', width=5,  bg='#cde5f9',
              font=font2).place(relx=0.48, rely=0.60, anchor='nw')
        Entry(entry_field, textvariable=ageP3, fg="black", width=5, font=font2,
              highlightthickness=1,).place(relx=0.56, rely=0.60, anchor='nw')

        Label(entry_field, text='Gender:', width=8,  bg='#cde5f9',
              font=font2).place(relx=0.68, rely=0.60, anchor='nw')
        genderEntry = Combobox(entry_field, textvariable=genderP3, width=10)
        genderEntry.place(relx=0.8, rely=0.60, anchor='nw')
        genderEntry['values'] = ('Male', 'Female', 'Other')
        genderEntry['state'] = 'readonly'
        genderEntry.current(0)

        # ================================================ROW 7===============================================================
        Label(entry_field, text='Pasenger 4:', width=10,  bg='#cde5f9',
              font=font2).place(relx=0.01, rely=0.65, anchor='nw')

        Label(entry_field, text='Name:', width=10,  bg='#cde5f9',
              font=font2).place(relx=0.01, rely=0.70, anchor='nw')
        Entry(entry_field, textvariable=nameP4, fg="black", width=25, font=font2,
              highlightthickness=1,).place(relx=0.15, rely=0.70, anchor='nw')

        Label(entry_field, text='Age:', width=5,  bg='#cde5f9',
              font=font2).place(relx=0.48, rely=0.70, anchor='nw')
        Entry(entry_field, textvariable=ageP4, fg="black", width=5, font=font2,
              highlightthickness=1,).place(relx=0.56, rely=0.70, anchor='nw')

        Label(entry_field, text='Gender:', width=8,  bg='#cde5f9',
              font=font2).place(relx=0.68, rely=0.70, anchor='nw')
        genderEntry = Combobox(entry_field, textvariable=genderP4, width=10)
        genderEntry.place(relx=0.8, rely=0.70, anchor='nw')
        genderEntry['values'] = ('Male', 'Female', 'Other')
        genderEntry['state'] = 'readonly'
        genderEntry.current(0)

        # ================================================ROW 8===============================================================
        Label(entry_field, text='Pasenger 5:', width=10,  bg='#cde5f9',
              font=font2).place(relx=0.01, rely=0.75, anchor='nw')

        Label(entry_field, text='Name:', width=10,  bg='#cde5f9',
              font=font2).place(relx=0.01, rely=0.80, anchor='nw')
        Entry(entry_field, textvariable=nameP5, fg="black", width=25, font=font2,
              highlightthickness=1,).place(relx=0.15, rely=0.80, anchor='nw')

        Label(entry_field, text='Age:', width=5,  bg='#cde5f9',
              font=font2).place(relx=0.48, rely=0.80, anchor='nw')
        Entry(entry_field, textvariable=ageP5, fg="black", width=5, font=font2,
              highlightthickness=1,).place(relx=0.56, rely=0.80, anchor='nw')

        Label(entry_field, text='Gender:', width=8,  bg='#cde5f9',
              font=font2).place(relx=0.68, rely=0.80, anchor='nw')
        genderEntry = Combobox(entry_field, textvariable=genderP5, width=10)
        genderEntry.place(relx=0.8, rely=0.80, anchor='nw')
        genderEntry['values'] = ('Male', 'Female', 'Other')
        genderEntry['state'] = 'readonly'
        genderEntry.current(0)

        # ================================================ROW 9===============================================================
        Label(entry_field, text='Pasenger 6:', width=10,  bg='#cde5f9',
              font=font2).place(relx=0.01, rely=0.85, anchor='nw')

        Label(entry_field, text='Name:', width=10,  bg='#cde5f9',
              font=font2).place(relx=0.01, rely=0.90, anchor='nw')
        Entry(entry_field, textvariable=nameP6, fg="black", width=25, font=font2,
              highlightthickness=1,).place(relx=0.15, rely=0.90, anchor='nw')

        Label(entry_field, text='Age:', width=5,  bg='#cde5f9',
              font=font2).place(relx=0.48, rely=0.90, anchor='nw')
        Entry(entry_field, textvariable=ageP6, fg="black", width=5, font=font2,
              highlightthickness=1,).place(relx=0.56, rely=0.90, anchor='nw')

        Label(entry_field, text='Gender:', width=8,  bg='#cde5f9',
              font=font2).place(relx=0.68, rely=0.90, anchor='nw')
        genderEntry = Combobox(entry_field, textvariable=genderP6, width=10)
        genderEntry.place(relx=0.8, rely=0.90, anchor='nw')
        genderEntry['values'] = ('Male', 'Female', 'Other')
        genderEntry['state'] = 'readonly'
        genderEntry.current(0)

        # ========================================TICKET DISPLAY WINDOW======================================================
        ticket = Text(booking_page,  width=70, height=20,
                      fg='white', bg='black', state=NORMAL)
        ticket.place(relx=0.5, rely=0.1, anchor='nw')
        scrx = Scrollbar(booking_page, orient=VERTICAL, command=ticket.yview)
        scrx.place(relx=0.951, rely=0.1, anchor='nw', height=320)

        ticket.config(yscrollcommand=scrx.set)
        set_ticket_window() #to set the text of the ticket window

        # ===========================================BUTTONS===================================================
        generate_ticket = Button(booking_page, text="Generate ticket", width=15, height=2, font=font2,
                                 borderwidth=0, bg="#0a578d", fg='white', cursor='hand2', command=validate)
        generate_ticket.place(relx=0.55, rely=0.8, anchor='c')

        book_ticket = Button(booking_page, text="Book ticket", width=15, height=2, font=font2,
                             borderwidth=0, bg="#0a578d", fg='white', command=lambda: booking(), state=DISABLED)
        book_ticket.place(relx=0.7, rely=0.8, anchor='c')
        
        reset_ticket = Button(booking_page, text="Reset", width=15, height=2, font=font2,
                             borderwidth=0, bg="#0a578d", fg='white', command=lambda: reset())
        reset_ticket.place(relx=0.85, rely=0.8, anchor='c')


    ticket_icon = PIL.Image.open('images/ticket.png')
    ticket_icon = ticket_icon.resize((100, 100))
    photo = ImageTk.PhotoImage(ticket_icon)

    ticket_booking = Frame(content, bg='white', width=500, height=120, cursor = 'hand2')
    ticket_booking.bind('<Button-1>', book_ticket)
    ticket_booking.place(relx=0.02, rely=0.12, anchor='nw')
    ticket_booking.image = photo

    t_icon = Label(ticket_booking, image=photo, bg='white')
    t_icon.place(relx=0.05, rely=0.14, anchor='nw')
    t_icon.image = photo

    book_head = Label(ticket_booking, text="Ticket Booking",
                      bg='white', font=font1, cursor = 'hand2')
    book_head.place(relx=0.6, rely=0.3, anchor='c')
    book_head.bind('<Button-1>', book_ticket)

    book_body = Label(
        ticket_booking, text="Embark on your dream journey!Book your\n ticket to any destination of your choice\n and make your travel dreams a reality!", bg='white', font=font2, cursor = 'hand2')
    book_body.place(relx=0.6, rely=0.65, anchor='c')
    book_body.bind('<Button-1>', book_ticket)

# ==============================TICKET CHECKING=========================================

    def check_ticket(event):
        nonlocal center_image, logo
        content.place_forget()  # erasing the menu
        
        # Re-sizing the logo imgae
        logo = logo.resize((100, 100))
        photo = ImageTk.PhotoImage(logo)
        center_image.config(image=photo)
        center_image.image = photo

        # Re-positoning the logo and head text
        center_image.place(relx=0.1, rely=0.11, anchor='c')
        head_line.place(relx=0.5, rely=0.1, anchor='c')
        title_line.place(relx=0.5, rely=0.15, anchor='c')

        #========================================VARIABLES=============================================
        pnr = StringVar()

    #=====================FUNCTION TO WRITE THE INFO OF TICKET AFTER FETCHING IT FROM DATABASE==================
        def ticket_info(form_left, form_right, msgbox):
            if pnr.get() != '' and pnr.get().isdigit() and len(pnr.get()) == 10:
                try:
                    sql = 'SELECT * FROM tickets WHERE pnr = ?'
                    val = (int(pnr.get()), )
                    mycursor.execute(sql, val)
                    data = mycursor.fetchone()
                    if data:
                        msgbox.config(fg = 'green', text = "Your ticket is confirmed")
                        pasengers = data[11].split(',')
                        pasengers = [i.split(':') for i in pasengers]
                        txt = f"PNR no: {data[0]}\n\nTrain no.: {data[1]}\n\nFrom: {data[2].upper()}\n\nTo: {data[3].upper()}\n\nDate of journey: {str(data[4])}\n\nClass: {data[5]}\n\nMeal: {data[6]}\n\nPhone no: {data[7]} \n\nCoach: {data[8]} \n\nFare: {data[9]} \n\nDate of booking: {data[10]}"
                        form_left.config(text = txt)
                        names = ""
                        count = 1
                        for i in pasengers:
                            names += F"PASENGER {count}: \nName: {i[0]}   Age: {i[1]}    Gender: {i[2]}    Berth: {i[3]}   Seat no: {i[4]}\n\n\n"
                            count += 1
                        form_right.config(text = names)
                    else:
                        msgbox.config(fg = 'red', text = "Your ticket is not booked, please book it first.")
                        form_left.config(text = "")
                        form_right.config(text = "")

                except Exception as e:
                    messagebox.showerror("Error", e)
            else:
                messagebox.showerror("Error", "Enter a valid PNR number")


    # ================================CHECKING FRAME======================================================
        checking_frame = Frame(mainframe, width=1250, height=550, bg='white')
        checking_frame.place(relx=0.5, rely=0.2, anchor='n')

    # ===================================BACK BUTTON==========================================
        back_btn = Button(checking_frame, text="\u2190 Back", font=font2,
                          borderwidth=0, bg='white', cursor='hand2', command=lambda: go_back(checking_frame))
        back_btn.place(relx=0.01, rely=0.01, anchor='nw')

    # ===================================HEAD LINE============================================
        Label(checking_frame, text='Ticket Checking', font=font1,
              fg='black', bg='white').place(relx=0.5, rely=0.03, anchor='c')

    #=======================================DATA DISPLAY AREAS=========================
        msgbox = Label(checking_frame, bg = 'white', font = font2)
        msgbox.place(relx = 0.5, rely = 0.1, anchor = 'nw')

        form_left = Label(checking_frame, fg = '#011938', bg = 'white', font = font2, anchor ='w', justify = 'left')
        form_left.place(relx = 0.1, rely = 0.25, anchor = 'nw')

        form_right = Label(checking_frame, fg = '#011938', bg = 'white', font = font2, anchor = 'w', justify = 'left')
        form_right.place(relx = 0.5, rely = 0.25, anchor = 'nw')
        
    #===========================================INPUT BOX==========================================
        Label(checking_frame, text = 'Enter pnr:', font = font2, fg = 'black', bg = 'white').place(relx = 0.05, rely = 0.1, anchor = 'nw')
        Entry(checking_frame, fg="black", width=20,font=font2, highlightthickness=1, textvariable = pnr).place(relx=0.13, rely=0.1, anchor='nw')
        Button(checking_frame, text = 'Check Status', width=15, height=1, font=font2, borderwidth=0, bg="#0a578d", fg='white', cursor = 'hand2', command = lambda: ticket_info(form_left, form_right, msgbox)).place(relx = 0.25, rely = 0.1, anchor = 'nw')


    cheking_icon = PIL.Image.open('images/checking.png')
    cheking_icon = cheking_icon.resize((105, 100))
    photo = ImageTk.PhotoImage(cheking_icon)

    checking = Frame(content, bg='white', width=500, height=120, cursor = 'hand2')
    checking.place(relx=0.52, rely=0.12, anchor='nw')
    checking.bind('<Button-1>', check_ticket)
    checking.image = photo

    c_icon = Label(checking, image=photo, bg='white')
    c_icon.place(relx=0.05, rely=0.14, anchor='nw')
    c_icon.image = photo

    check_head = Label(checking, text="Ticket Checking",
                       bg='white', font=font1, cursor = 'hand2')
    check_head.place(relx=0.6, rely=0.3, anchor='c')
    check_head.bind('<Button-1>', check_ticket)

    check_body = Label(
        checking, text="Unlock the Magic:\nYour Ticket Awaits! Check Anytime,\nAnywhere with Just One Click!", bg='white', font=font2, cursor = 'hand2')
    check_body.place(relx=0.6, rely=0.65, anchor='c')
    check_body.bind('<Button-1>', check_ticket)

# ================================TICKET CANCELLING====================================

    def cancel_ticket(event):
        nonlocal center_image, logo
        content.place_forget()  # erasing the menu
        
        # Re-sizing the logo imgae
        logo = logo.resize((100, 100))
        photo = ImageTk.PhotoImage(logo)
        center_image.config(image=photo)
        center_image.image = photo

        # Re-positoning the logo and head text
        center_image.place(relx=0.1, rely=0.11, anchor='c')
        head_line.place(relx=0.5, rely=0.1, anchor='c')
        title_line.place(relx=0.5, rely=0.15, anchor='c')

        #========================================VARIABLES=============================================
        pnr = StringVar()

    #=====================FUNCTION TO WRITE THE INFO OF TICKET AFTER FETCHING IT FROM DATABASE==================
        def ticket_info(form_left, form_right, msgbox, cancel_btn):
            if pnr.get() != '' and pnr.get().isdigit() and len(pnr.get()) == 10:
                try:
                    sql = 'SELECT * FROM tickets WHERE pnr = ?'
                    val = (int(pnr.get()), )
                    mycursor.execute(sql, val)
                    data = mycursor.fetchone()
                    if data:
                        msgbox.config(fg = 'green', text = "Your ticket is confirmed")
                        txt = f"PNR no: {data[0]}\n\nTrain no.: {data[1]}\n\nFrom: {data[2].upper()}\n\nTo: {data[3].upper()}\n\nDate of journey: {str(data[4])}\n\nClass: {data[5]}\n\nMeal: {data[6]}\n\nPhone no: {data[7]} \n\nCoach: {data[8]} \n\nFare: {data[9]} \n\nDate of booking: {data[10]}"
                        form_left.config(text = txt)
                        pasengers = data[11].split(',')
                        pasengers = [i.split(':') for i in pasengers]
                        names = ""
                        count = 1
                        for i in pasengers:
                            names += F"PASENGER {count}: \nName: {i[0]}   Age: {i[1]}    Gender: {i[2]}    Berth: {i[3]}   Seat no: {i[4]}\n\n\n"
                            count += 1
                        form_right.config(text = names)
                        cancel_btn.place(relx = 0.4, rely = 0.9, anchor = 'c')
                    else:
                        msgbox.config(fg = 'red', text = "Your ticket is not booked, please book it first.")
                        form_left.config(text = "")
                        form_right.config(text = "")
                        cancel_btn.place_forget()

                except Exception as e:
                    messagebox.showerror("Error", e)
            else:
                messagebox.showerror("Error", "Enter a valid PNR number")

    #=================================CANCEL TICKET FUNCTION=======================================
        def cancel_ticket():
            status = messagebox.askyesno("Proceed", "Do you really want to cancel the ticket?")
            if status:
                try:
                    sql = "DELETE FROM tickets WHERE pnr = ?"
                    val = (int(pnr.get()), )
                    mycursor.execute(sql, val)
                    mydb.commit()
                    messagebox.showinfo("Done", "cancelled the ticket.")
                    form_left.config(text = "")
                    form_right.config(text = "")
                    msgbox.config(text = "")
                    cancel_btn.place_forget()
                except Exception as e:
                    messagebox.showerror("Error", e)
            else:
                return

    # ================================CHECKING FRAME======================================================
        cancel_frame = Frame(mainframe, width=1250, height=550, bg='white')
        cancel_frame.place(relx=0.5, rely=0.2, anchor='n')

    # ===================================BACK BUTTON==========================================
        back_btn = Button(cancel_frame, text="\u2190 Back", font=font2,
                          borderwidth=0, bg='white', cursor='hand2', command=lambda: go_back(cancel_frame))
        back_btn.place(relx=0.01, rely=0.01, anchor='nw')

    # ===================================HEAD LINE============================================
        Label(cancel_frame, text='Ticket Cancelling', font=font1,
              fg='black', bg='white').place(relx=0.5, rely=0.03, anchor='c')

    #=======================================DATA DISPLAY AREAS=========================
        msgbox = Label(cancel_frame, bg = 'white', font = font2)
        msgbox.place(relx = 0.5, rely = 0.1, anchor = 'nw')

        form_left = Label(cancel_frame, fg = '#011938', bg = 'white', font = font2, anchor ='w', justify = 'left')
        form_left.place(relx = 0.1, rely = 0.25, anchor = 'nw')

        form_right = Label(cancel_frame, fg = '#011938', bg = 'white', font = font2, anchor = 'w', justify = 'left')
        form_right.place(relx = 0.5, rely = 0.25, anchor = 'nw')
        
    #===========================================INPUT BOX==========================================
        Label(cancel_frame, text = 'Enter pnr:', font = font2, fg = 'black', bg = 'white').place(relx = 0.05, rely = 0.1, anchor = 'nw')
        Entry(cancel_frame, fg="black", width=20,font=font2, highlightthickness=1, textvariable = pnr).place(relx=0.13, rely=0.1, anchor='nw')
        Button(cancel_frame, text = 'Check Status', width=15, height=1, font=font2, borderwidth=0, bg="#0a578d", fg='white', cursor = 'hand2', command = lambda: ticket_info(form_left, form_right, msgbox, cancel_btn)).place(relx = 0.25, rely = 0.1, anchor = 'nw')

    #=========================================CANCEL BUTTON========================================
        cancel_btn = Button(cancel_frame, text = 'Cancel Ticket', width=15, height=2, font=font2, borderwidth=0, bg="#9f0303", fg='white', cursor = 'hand2', command = cancel_ticket)
        

    canceling_icon = PIL.Image.open('images/cancel.png')
    canceling_icon = canceling_icon.resize((105, 100))
    photo = ImageTk.PhotoImage(canceling_icon)

    canceling = Frame(content, bg='white', width=500, height=120, cursor = 'hand2')
    canceling.place(relx=0.02, rely=0.57, anchor='nw')
    canceling.bind('<Button-1>', cancel_ticket)
    canceling.image = photo

    cancel_icon = Label(canceling, image=photo, bg='white')
    cancel_icon.place(relx=0.05, rely=0.14, anchor='nw')
    cancel_icon.image = photo

    cancel_head = Label(canceling, text="Ticket Canceling",
                        bg='white', font=font1, cursor = 'hand2')
    cancel_head.place(relx=0.6, rely=0.3, anchor='c')
    cancel_head.bind('<Button-1>', cancel_ticket)

    cancel_body = Label(
        canceling, text="Seamless cancellations, hassle-free travels.\n Unlock the power to cancel train tickets\n with ease and travel worry-free.", bg='white', font=font2, cursor = 'hand2')
    cancel_body.place(relx=0.6, rely=0.65, anchor='c')
    cancel_body.bind('<Button-1>', cancel_ticket)

# =============================TRAVEL HISTORY======================================

    def see_history(event):
        nonlocal center_image, logo
        content.place_forget()

    # Re-sizing the logo imgae
        logo = logo.resize((100, 100))
        photo = ImageTk.PhotoImage(logo)
        center_image.config(image=photo)
        center_image.image = photo

    # Re-positoning the logo and head text
        center_image.place(relx=0.1, rely=0.11, anchor='c')
        head_line.place(relx=0.5, rely=0.1, anchor='c')
        title_line.place(relx=0.5, rely=0.15, anchor='c')

    # ================================HISTORY FRAME======================================================
        history_page = Frame(mainframe, width=1250, height=550, bg='white')
        history_page.place(relx=0.5, rely=0.2, anchor='n')

    # ===================================BACK BUTTON==========================================
        back_btn = Button(history_page, text="\u2190 Back", font=font2,
                          borderwidth=0, bg='white', cursor='hand2', command= lambda: go_back(history_page))
        back_btn.place(relx=0.01, rely=0.01, anchor='nw')

    # ===================================HEAD LINE============================================
        Label(history_page, text='Ticket History', font=font1,
              fg='black', bg='white').place(relx=0.5, rely=0.03, anchor='c')

    #=====================================SCROLLABLE DISPLAY FRAME TO SHOW INFO=======================================
        container = Frame(history_page, width = 1250, height = 500)
        canvas = Canvas(container, width = 1250, height = 500, bg = 'white')
        scrollbar = Scrollbar(container, orient="vertical", command=canvas.yview)
        scrollable_frame = Frame(canvas, bg = 'white', width = 850)

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(
                scrollregion=canvas.bbox("all")
            )
        )
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

    #===========================================FETCHING RECORDS TO DISPLAY=============================================
        mycursor.execute( 'SELECT * FROM tickets')
        results = mycursor.fetchall()

    #============================================WINDOW TO DISPLAY DETAIL RECORDS=======================================
        def show_detail(data):
            details = Frame(container, width = 1250, height = 500, bg = '#bad3e4')
            details.place(in_ = container, relx = 0.5, rely = 0.5, anchor = 'c')
            Label(details, text = "Detailed Information", font = font1, bg = '#bad3e4', fg = 'black').place(relx = 0.5, rely = 0.01, anchor = 'n')

            txt = f"PNR no: {data[0]}\n\nTrain no.: {data[1]}\n\nFrom: {data[2].upper()}\n\nTo: {data[3].upper()}\n\nDate of journey: {str(data[4])}\n\nClass: {data[5]} \n\nMeal: {data[6]} \n\nPhone no: {data[7]} \n\nCoach: {data[8]} \n\nFare: {data[9]} \n\nDate of Booking: {data[10]}"
            Label(details, text = txt, font = font2, bg = '#bad3e4', anchor ='w', justify = 'left').place(relx = 0.1, rely = 0.5, anchor = 'w')

            pasengers = data[11].split(',')
            pasengers = [i.split(':') for i in pasengers]
            names = ""
            count = 1
            for i in pasengers:
                names += F"PASENGER {count}: \nName: {i[0]}   Age: {i[1]}    Gender: {i[2]}    Berth: {i[3]}   Seat no: {i[4]}\n\n\n"
                count += 1
            Label(details, text = names, font = font2, bg = '#bad3e4', anchor ='w', justify = 'left').place(relx = 0.55, rely = 0.55, anchor = 'w')

        #=====================================================CLOSE BUTTON=====================================================
            close_btn = Button(details, text="\u274C", font='consolas 20 bold', bg = '#bad3e4', borderwidth=0, cursor='hand2', fg = 'red', command= lambda: details.place_forget())
            close_btn.place(relx=0.99, rely=0.05, anchor='e')

    #=============================================DISPLAY BRIEF RECORDS=================================================
        for i in results:
            name = Label(scrollable_frame, height=7, width = 170, bg = '#bad3e4')
            name.pack(pady = 10)
            Label(name, text = f"{i[2].upper()} \u27f6 {i[3].upper()}", font = font1, bg = '#bad3e4').place(in_ = name, relx = 0.4, rely = 0.1, anchor = 'w')
            Label(name, text = f"PNR: {i[0]}", font = font1, bg = '#bad3e4').place(in_ = name, relx = 0.1, rely = 0.1, anchor = 'e')
            Label(name, text = f"Date of journey: {i[4]}", font = font1, bg = '#bad3e4').place(in_ = name, relx = 0.7, rely = 0.1, anchor = 'w')
            Label(name, text = f"Train no: {i[1]}\t\t\tPasengers: {len(i[11].split(','))}\t\t\tFare: \u20B9{i[9]}", font = font4, bg = '#bad3e4').place(in_ = name, relx = 0.1, rely = 0.5, anchor = 'w')
            link = Label(name, text = f"Click here for more details...", font = font2, fg = 'blue', bg = '#bad3e4', cursor = 'hand2')
            link.place(in_ = name, relx = 0.7, rely = 0.9, anchor = 'w')
            # Label(name, text = "_"*175, font = font3, bg = '#bad3e4').place(in_ = name, relx = 0, rely = 1, anchor = 's')
            link.bind('<Button-1>', lambda e: show_detail(i))


        container.place(relx = 0.5, rely = 0.52, anchor = 'c')
        canvas.place(relx = 0, rely = 0.5, anchor = 'w')
        scrollbar.place(relx = 1, rely = 0.5, anchor = 'e', height = 500)


    history_icon = PIL.Image.open('images/search_ticket.png')
    history_icon = history_icon.resize((105, 100))
    photo = ImageTk.PhotoImage(history_icon)

    history = Frame(content, bg='white', width=500, height=120, cursor = 'hand2')
    history.place(relx=0.52, rely=0.57, anchor='nw')
    history.bind('<Button-1>', see_history)
    history.image = photo

    history_icon = Label(history, image=photo, bg='white', cursor = 'hand2')
    history_icon.place(relx=0.05, rely=0.14, anchor='nw')
    history_icon.image = photo

    history_head = Label(history, text="Travel History",
                         bg='white', font=font1, cursor = 'hand2')
    history_head.place(relx=0.6, rely=0.3, anchor='c')
    history_head.bind('<Button-1>', see_history)

    history_body = Label(
        history, text="Rediscover memories, relive adventures:\n See travel history and cherish the days\n that shaped your journey", bg='white', font=font2, cursor = 'hand2')
    history_body.place(relx=0.6, rely=0.65, anchor='c')
    history_body.bind('<Button-1>', see_history)

window.mainloop()
