from tkinter import *
from tkinter import ttk, messagebox
import mysql.connector
from PIL import Image, ImageTk


class Register:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1280x700+50+50")
        self.root.title("Register")
        self.root.resizable(0, 0)

        # DB connection
        try:
            self.db = mysql.connector.connect(
                host="localhost",
                user="root",
                password="Admin7017@",  # Replace with your MySQL password
                database="student_management"
            )
            self.cursor = self.db.cursor()
        except mysql.connector.Error as err:
            messagebox.showerror(
                "Database Error", f"Could not connect:\n{err}")
            root.destroy()
            return

        # Frame
        self.register_frame = Frame(self.root)
        self.register_frame.pack(fill=BOTH, expand=1)
        self.create_widget()

        back = Image.open("Images/back.png").resize((60, 60))
        self.back_img = ImageTk.PhotoImage(back)

        Button(self.register_frame, image=self.back_img, relief=FLAT,
               cursor="hand2", command=self.go_back).place(x=20, y=25)

    def go_back(self):
        from login import StudentManagementApp
        value = messagebox.askyesno("Important", "Do you want to Go Back?")
        if value == True:
            self.register_frame.destroy()
            StudentManagementApp(self.root)

    def create_widget(self):
        # Heading
        Label(self.register_frame, text="Registration", fg="dodgerblue",
              font=("Arial", 40, "bold")).place(x=120, y=20)
        Label(self.register_frame, bg="black").place(
            x=120, y=80, width=70, height=2)
        Label(self.register_frame, bg="black").place(
            x=225, y=80, width=210, height=2)

        # Full Name / Username
        Label(self.register_frame, text="Full Name",
              font=("Arial", 18)).place(x=100, y=160)
        self.fullname_entry = Entry(self.register_frame, font=("Arial", 18))
        self.fullname_entry.place(x=300, y=160, width=300)

        Label(self.register_frame, text="Username",
              font=("Arial", 18)).place(x=700, y=160)
        self.username_entry = Entry(self.register_frame, font=("Arial", 18))
        self.username_entry.place(x=900, y=160, width=300)

        # Email / Phone
        Label(self.register_frame, text="Email",
              font=("Arial", 18)).place(x=100, y=240)
        self.email_entry = Entry(self.register_frame, font=("Arial", 18))
        self.email_entry.place(x=300, y=240, width=300)

        Label(self.register_frame, text="Phone Number",
              font=("Arial", 18)).place(x=700, y=240)
        self.phone_entry = Entry(self.register_frame, font=("Arial", 18))
        self.phone_entry.place(x=900, y=240, width=300)

        # Aadhaar / Gender
        Label(self.register_frame, text="Aadhaar Number",
              font=("Arial", 18)).place(x=100, y=320)
        self.aadhaar_entry = Entry(self.register_frame, font=("Arial", 18))
        self.aadhaar_entry.place(x=300, y=320, width=300)

        Label(self.register_frame, text="Gender",
              font=("Arial", 18)).place(x=700, y=320)
        self.gender_var = StringVar()
        gender_combo = ttk.Combobox(self.register_frame, textvariable=self.gender_var, width=25,
                                    values=["Male", "Female", "Other"], font=("Arial", 14), state="readonly")
        gender_combo.place(x=900, y=320)
        gender_combo.set("Select")

        # Password / Confirm Password
        Label(self.register_frame, text="Password",
              font=("Arial", 18)).place(x=100, y=400)
        self.password_entry = Entry(
            self.register_frame, font=("Arial", 18), show="*")
        self.password_entry.place(x=300, y=400, width=300)

        Label(self.register_frame, text="Confirm Password",
              font=("Arial", 18)).place(x=690, y=400)
        self.confirm_password_entry = Entry(
            self.register_frame, font=("Arial", 18), show="*")
        self.confirm_password_entry.place(x=900, y=400, width=300)

        # Register Button
        Button(self.register_frame, text="Register", font=("Arial", 20, "bold"),
               fg="white", bg="dodgerblue", width=15, command=self.register_user).place(x=500, y=500)

    def register_user(self):
        full_name = self.fullname_entry.get().strip()
        username = self.username_entry.get().strip()
        email = self.email_entry.get().strip()
        phone = self.phone_entry.get().strip()
        aadhaar = self.aadhaar_entry.get().strip()
        gender = self.gender_var.get()
        password = self.password_entry.get()
        confirm_password = self.confirm_password_entry.get()

        # Validation
        if not (full_name and username and email and phone and len(phone) == 10 and aadhaar and len(aadhaar) == 12 and gender != "Select" and password and confirm_password):
            messagebox.showwarning("Input Error", "All fields are required!")
            return

        if password != confirm_password:
            messagebox.showerror("Password Error", "Passwords do not match!")
            return

        try:
            query = """INSERT INTO user_info
                       (full_name, username, email, user_password, gender, phno, aadhar_number)
                       VALUES (%s, %s, %s, %s, %s, %s, %s)"""
            self.cursor.execute(
                query, (full_name, username, email, password, gender, phone, aadhaar))
            self.db.commit()

            messagebox.showinfo("Success", "Registration Successful!")

            # Close connection only after success
            self.cursor.close()
            self.db.close()

            from login import StudentManagementApp
            self.clear_fields()
            self.register_frame.destroy()
            StudentManagementApp(self.root)

        except mysql.connector.IntegrityError as e:
            messagebox.showerror(
                "Error", f"Duplicate entry or invalid data:\n{e}")
        except mysql.connector.Error as e:
            messagebox.showerror("Database Error", f"{e}")

    def clear_fields(self):
        self.fullname_entry.delete(0, END)
        self.username_entry.delete(0, END)
        self.email_entry.delete(0, END)
        self.phone_entry.delete(0, END)
        self.aadhaar_entry.delete(0, END)
        self.gender_var.set("Select")
        self.password_entry.delete(0, END)
        self.confirm_password_entry.delete(0, END)


if __name__ == "__main__":
    root = Tk()
    app = Register(root)
    root.mainloop()
