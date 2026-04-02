from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import mysql.connector


class StudentManagementApp:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1280x700+50+50")
        self.root.title("Student Management")
        self.root.resizable(0, 0)

        # DB connection
        try:
            self.db = mysql.connector.connect(
                host="localhost",
                user="root",
                password="Admin7017@",      # your MySQL password
                database="student_management"
            )
            self.cursor = self.db.cursor(buffered=True)
        except mysql.connector.Error as err:
            messagebox.showerror(
                "Database Error", f"Could not connect to database:\n{err}")
            root.destroy()
            return

        # Frame
        self.login_frame = Frame(self.root, bg="white")
        self.login_frame.pack(fill=BOTH, expand=1)

        self.create_login_widgets()
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.root.bind("<Escape>", lambda event: self.on_closing())

        left_img = Image.open("Images/man.png").resize((600, 900))
        self.left_image = ImageTk.PhotoImage(left_img)
        left_image_label = Label(
            self.login_frame, image=self.left_image, bg="white")
        left_image_label.place(x=0, y=0)

    def create_login_widgets(self):
        try:
            img2 = Image.open("Images/userImage.png").resize((200, 200))
            self.UserImage = ImageTk.PhotoImage(img2)
            user_image_label = Label(
                self.login_frame, image=self.UserImage, bg="white")
            user_image_label.place(x=800, y=80)
        except Exception as e:
            messagebox.showerror("User Image Error", f"{e}")
            pass

        # Heading-Login to Student Management
        Label(self.login_frame, text="Login to Student Management", fg="dodgerblue", bg="white",
              font="arial 26 bold").place(x=660, y=310)

        # Username
        Label(self.login_frame, text="Username", bg="white",
              font="arial 25 bold").place(x=680, y=380)
        self.username_entry = Entry(
            self.login_frame, font="arial 24", width=15, justify=CENTER, relief=SOLID)
        self.username_entry.place(x=860, y=380)

        # Password
        Label(self.login_frame, text="Password",
              font="arial 25 bold", bg="white").place(x=680, y=450)
        self.password_entry = Entry(
            self.login_frame, font="arial 24", width=15, justify=CENTER, relief=SOLID, show="*")
        self.password_entry.place(x=860, y=450)

        # Register button
        Button(self.login_frame, text="Login", fg="black", bg="#f5f5f5", font="arial 23", width=8, relief=RIDGE,
               command=self.login).place(x=720, y=540)

        Button(self.login_frame, text="Register", fg="white", bg="dodgerblue",
               font="arial 23", width=8, command=self.register).place(x=920, y=540)

    def register(self):
        from register import Register
        self.login_frame.destroy()
        Register(self.root)

    def login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get()

        if not username or not password:
            messagebox.showwarning(
                "Input Error", "Please enter both username and password")
            return
        try:
            # Fetch only username and password
            query = "SELECT full_name ,username, user_password FROM user_info WHERE username=%s"
            self.cursor.execute(query, (username,))
            result = self.cursor.fetchone()

            if result:
                db_fullName, db_username, db_password = result
                if password == db_password:
                    messagebox.showinfo(
                        "Login Success", f"Welcome, {db_fullName}!")
                    # Proceed to next screen
                    self.login_frame.destroy()
                    from dashboard import Home
                    Home(self.root)
                else:
                    messagebox.showerror("Login Failed", "Incorrect password")
            else:
                messagebox.showerror(
                    "Login Failed", "Username not found \nKindly Register")
        except mysql.connector.Error as e:
            messagebox.showerror("Database Error", f"Error: {e}")
        # finally:
        #     self.cursor.close()
        #     self.db.close()

    def on_closing(self):
        if hasattr(self, "cursor") and self.cursor:
            self.cursor.close()
        if hasattr(self, "db") and self.db:
            self.db.close()
        self.root.destroy()


if __name__ == "__main__":
    root = Tk()
    app = StudentManagementApp(root)
    root.mainloop()
