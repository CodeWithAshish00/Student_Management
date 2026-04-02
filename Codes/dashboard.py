from tkinter import *
from tkinter import ttk, messagebox, filedialog
from PIL import Image, ImageTk
from datetime import datetime
from database_functionality import studentDB
import mysql.connector
import pandas as pd


class Home:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1280x700+50+50")
        self.root.title("DashBoard")
        self.root.resizable(0, 0)

        self.home_frame = Frame(self.root, bg="#e4f0f4")
        self.home_frame.pack(fill=BOTH, expand=1)

        self.create_left_widgets()
        self.create_right_widgets()
        self.display_time()

        # creating Logout Widget
        img = Image.open("Images/logout.png").resize((40, 40))
        self.logout_image = ImageTk.PhotoImage(img)
        Button(self.home_frame, image=self.logout_image, relief=FLAT, cursor="hand2",
               activebackground="red", bg="#e4f0f4", command=self.logout).place(x=1200, y=10)

    def open_add_student_window(self):
        student_db = studentDB()  # Create database object

        def check():
            # Validate entries
            name = name_entry.get().strip()
            gender = gender_var.get().strip()
            dob = dob_entry.get().strip()
            mobile = mobile_entry.get().strip()
            email = email_entry.get().strip()
            address = address_text.get("1.0", "end").strip()

            if not (name and gender and dob and mobile and email and address):
                messagebox.showerror(
                    "Error", "All fields are required!\n\tOR\nEntered Details are wrong", parent=add_window)
                return False

            # Insert student
            res = student_db.add_student(
                name, gender, dob, mobile, email, address)
            if res is True:
                messagebox.showinfo("Success", "Data Inserted Successfully")
                add_window.destroy()  # Close window after success
            else:
                messagebox.showerror(
                    "Error", f"Failed to insert:\n{res}", parent=add_window)

        add_window = Toplevel(self.root, bg="white")
        add_window.title("Add Student")
        add_window.geometry("+50+50")
        add_window.resizable(0, 0)
        add_window.grab_set()

        # --- Labels and Entries ---
        # Name
        Label(add_window, text="Name", font="Arial 14 bold", bg="white").grid(
            row=0, column=0, padx=20, pady=10, sticky=W)
        name_entry = Entry(add_window, font="Arial 14", width=25, relief=SOLID)
        name_entry.grid(row=0, column=1, padx=20, pady=10)

        # Gender
        Label(add_window, text="Gender", font="Arial 14 bold", bg="white").grid(
            row=1, column=0, padx=20, pady=10, sticky=W)
        gender_var = StringVar()
        ttk.Combobox(add_window, textvariable=gender_var, font="Arial 14", values=[
                     "Male", "Female", "Other"], state="readonly", width=23).grid(row=1, column=1, padx=20, pady=10)

        # D.O.B
        Label(add_window, text="D.O.B (YYYY-MM-DD)", font="Arial 14 bold",
              bg="white").grid(row=2, column=0, padx=20, pady=10, sticky=W)
        dob_entry = Entry(add_window, font="Arial 14", width=25, relief=SOLID)
        dob_entry.grid(row=2, column=1, padx=20, pady=10)

        # Mobile
        Label(add_window, text="Mobile Number", font="Arial 14 bold",
              bg="white").grid(row=3, column=0, padx=20, pady=10, sticky=W)
        mobile_entry = Entry(add_window, font="Arial 14",
                             width=25, relief=SOLID)
        mobile_entry.grid(row=3, column=1, padx=20, pady=10)

        # Email
        Label(add_window, text="Email", font="Arial 14 bold", bg="white").grid(
            row=4, column=0, padx=20, pady=10, sticky=W)
        email_entry = Entry(add_window, font="Arial 14",
                            width=25, relief=SOLID)
        email_entry.grid(row=4, column=1, padx=20, pady=10)

        # Address
        Label(add_window, text="Address", font="Arial 14 bold", bg="white").grid(
            row=5, column=0, padx=20, pady=10, sticky=W)
        address_text = Text(add_window, font="Arial 14",
                            width=25, height=5, relief=SOLID)
        address_text.grid(row=5, column=1, padx=20, pady=10)

        # Add button
        Button(add_window, text="Add Student", font="Arial 14 bold",
               bg="Dodgerblue", command=check).grid(row=6, columnspan=2, pady=10)

    def search_student(self):
        def searching():
            # Collect field values and convert empty strings to None
            id_val = id_entry.get().strip() or None
            name_val = name_entry.get().strip() or None
            gender_val = gender_var.get().strip() or None
            dob_val = dob_entry.get().strip() or None
            mobile_val = mobile_entry.get().strip() or None
            email_val = email_entry.get().strip() or None
            address_val = address_text.get("1.0", "end").strip() or None

            # If all fields are empty
            if not any([id_val, name_val, gender_val, dob_val, mobile_val, email_val, address_val]):
                messagebox.showerror(
                    "Error", "Please enter at least one search field.", parent=search_window)
                return

            # Create DB object
            db = studentDB()

            # Call the search method
            self.result = db.search_student(id=id_val, name=name_val, gender=gender_val,
                                            dob=dob_val, mobile=mobile_val, email=email_val, address=address_val)

            # Handle result
            if isinstance(self.result, str):
                messagebox.showerror(
                    "Error", f"Database Error: {self.result}", parent=search_window)
            elif not self.result:
                messagebox.showinfo(
                    "No Results", "No matching student records found.", parent=search_window)
            else:
                # Clear old data in Treeview
                for item in self.student_table.get_children():
                    self.student_table.delete(item)

                # Insert new results into Treeview
                for row in self.result:
                    self.student_table.insert("", END, values=row)

                messagebox.showinfo(
                    "Success", f"Found {len(self.result)} record(s).", parent=search_window)

            # Close DB safely
            db.cursor.close()
            db.conn.close()

        # --- GUI for search window ---
        search_window = Toplevel(bg="white")
        search_window.geometry("+50+50")
        search_window.title("Search Student")
        search_window.resizable(0, 0)
        search_window.grab_set()

        # Labels and entries
        Label(search_window, text="Id", font="Arial 14 bold", bg="white").grid(
            row=0, column=0, padx=20, pady=10, sticky=W)
        id_entry = Entry(search_window, font="Arial 14",
                         width=25, relief=SOLID)
        id_entry.grid(row=0, column=1, padx=20, pady=10)

        Label(search_window, text="Name", font="Arial 14 bold", bg="white").grid(
            row=1, column=0, padx=20, pady=10, sticky=W)
        name_entry = Entry(search_window, font="Arial 14",
                           width=25, relief=SOLID)
        name_entry.grid(row=1, column=1, padx=20, pady=10)

        Label(search_window, text="Gender", font="Arial 14 bold", bg="white").grid(
            row=2, column=0, padx=20, pady=10, sticky=W)
        gender_var = StringVar()
        ttk.Combobox(search_window, textvariable=gender_var, font="Arial 14",
                     values=["Male", "Female", "Other"], state="readonly", width=23).grid(row=2, column=1, padx=20, pady=10)

        Label(search_window, text="D.O.B (YYYY-MM-DD)", font="Arial 14 bold",
              bg="white").grid(row=3, column=0, padx=20, pady=10, sticky=W)
        dob_entry = Entry(search_window, font="Arial 14",
                          width=25, relief=SOLID)
        dob_entry.grid(row=3, column=1, padx=20, pady=10)

        Label(search_window, text="Mobile Number", font="Arial 14 bold",
              bg="white").grid(row=4, column=0, padx=20, pady=10, sticky=W)
        mobile_entry = Entry(search_window, font="Arial 14",
                             width=25, relief=SOLID)
        mobile_entry.grid(row=4, column=1, padx=20, pady=10)

        Label(search_window, text="Email", font="Arial 14 bold", bg="white").grid(
            row=5, column=0, padx=20, pady=10, sticky=W)
        email_entry = Entry(search_window, font="Arial 14",
                            width=25, relief=SOLID)
        email_entry.grid(row=5, column=1, padx=20, pady=10)

        Label(search_window, text="Address", font="Arial 14 bold", bg="white").grid(
            row=6, column=0, padx=20, pady=10, sticky=W)
        address_text = Text(search_window, font="Arial 14",
                            width=25, height=5, relief=SOLID)
        address_text.grid(row=6, column=1, padx=20, pady=10)

        # Search button
        Button(search_window, text="Search Student", font="Arial 14 bold",
               bg="Dodgerblue", command=searching).grid(row=7, columnspan=2, pady=10)

    def connect_to_database(self):
        try:
            # Connect to database
            self.db = mysql.connector.connect(
                # host=self.host_entry.get(),
                # user=self.username_entry.get(),
                # password=self.password_entry.get(),
                host="localhost",
                user="root",
                password="Admin7017@",
                database="student_management"
            )
            self.cursor = self.db.cursor()
            messagebox.showinfo(
                "Connection", "Connection Established Successfully", parent=self.connectionWindow)

            # Create table if not exists
            query = """
            CREATE TABLE IF NOT EXISTS student(
                Id INT NOT NULL PRIMARY KEY AUTO_INCREMENT,
                Name VARCHAR(30),
                Gender VARCHAR(10),
                DOB DATE,
                Mobile VARCHAR(15),
                Email VARCHAR(50),
                Address VARCHAR(100),
                Created_Date DATE,
                Created_Time TIME
            )
            """
            self.cursor.execute(query)
            self.db.commit()

            self.add_btn.config(state=NORMAL)
            self.search_btn.config(state=NORMAL)
            self.delete_btn.config(state=NORMAL)
            self.update_btn.config(state=NORMAL)
            self.show_btn.config(state=NORMAL)
            self.export_btn.config(state=NORMAL)

            # Close connection window
            self.connectionWindow.destroy()
        except mysql.connector.Error as e:
            messagebox.showerror(
                "Connection Error", f"Failed to connect or create table:\n{e}", parent=self.connectionWindow)
        finally:
            # Close cursor and connection if they exist
            if hasattr(self, 'cursor') and self.cursor:
                self.cursor.close()
            if hasattr(self, 'db') and self.db:
                self.db.close()

    def on_connection_window_close(self):
        """Handle red cross on connection window safely"""
        if hasattr(self, 'cursor') and self.cursor:
            self.cursor.close()
        if hasattr(self, 'db') and self.db:
            self.db.close()
        self.connectionWindow.destroy()

    def display_time(self):
        now = datetime.now()
        current_date = "Date: " + now.strftime("%d/%m/%Y")
        self.date_label = Label(
            self.home_frame, text=current_date, font="Arial 17", bg="#e4f0f4")
        self.date_label.place(x=190, y=70)

        self.time_label = Label(self.home_frame, text="",
                                font="Arial 17", bg="#e4f0f4")
        self.time_label.place(x=190, y=30)

        def change_current_info():
            current_time = "Time: " + datetime.now().strftime("%I:%M:%S %p")
            self.time_label.config(text=current_time)
            self.home_frame.after(1000, change_current_info)

        change_current_info()

    def create_toplevel(self):
        self.connectionWindow = Toplevel(bg='white')
        self.connectionWindow.grab_set()
        self.connectionWindow.geometry("500x300+70+70")
        self.connectionWindow.resizable(0, 0)
        self.connectionWindow.title('Connection')

        self.connectionWindow.protocol(
            "WM_DELETE_WINDOW", self.on_connection_window_close)

        Label(self.connectionWindow, text="Host Name", font="Arial 17",
              bg='white').grid(row=0, column=0, padx=25, pady=(20, 10))
        self.host_entry = Entry(self.connectionWindow,
                                font="Arial 17", relief=SOLID)
        self.host_entry.grid(row=0, column=1, pady=(20, 10))

        Label(self.connectionWindow, text="Username", font="Arial 17",
              bg='white').grid(row=1, column=0, padx=25, pady=10)
        self.username_entry = Entry(
            self.connectionWindow, font="Arial 17", relief=SOLID)
        self.username_entry.grid(row=1, column=1)

        Label(self.connectionWindow, text="Password", font="Arial 17",
              bg='white').grid(row=2, column=0, padx=25, pady=10)
        self.password_entry = Entry(
            self.connectionWindow, font="Arial 17", relief=SOLID, show="*")
        self.password_entry.grid(row=2, column=1)

        Button(self.connectionWindow, text="Connect", font="Arial 18",
               relief=GROOVE, command=self.connect_to_database).place(x=200, y=200)

    def create_left_widgets(self):
        img = Image.open("Images/student.png").resize((130, 130))
        self.image = ImageTk.PhotoImage(img)
        Label(self.home_frame, image=self.image,
              bg="#e4f0f4").place(x=20, y=0)

        self.left_panel = Frame(
            self.home_frame, width=400, height=520, bg="#46636d")
        self.left_panel.place(x=30, y=140)

        self.add_btn = Button(self.left_panel, text="Add Student", width=15, height=2, cursor="hand2", relief=SOLID,
                              font="arial 14", state=DISABLED, command=self.open_add_student_window)
        self.add_btn.place(x=25, y=30)

        self.search_btn = Button(self.left_panel, text="Search Student", width=15, height=2, cursor="hand2", relief=SOLID,
                                 font="arial 14", state=DISABLED, command=self.search_student)
        self.search_btn.place(x=210, y=30)

        self.delete_btn = Button(self.left_panel, text="Delete Student", width=15, height=2, cursor="hand2", relief=SOLID,
                                 font="arial 14", state=DISABLED, command=self.delete_student)
        self.delete_btn.place(x=25, y=130)

        self.update_btn = Button(self.left_panel, text="Update Student", width=15, height=2, cursor="hand2", relief=SOLID,
                                 font="arial 14", state=DISABLED, command=self.update_student)
        self.update_btn.place(x=210, y=130)

        self.show_btn = Button(self.left_panel, text="Show Student", width=15, height=2, cursor="hand2", relief=SOLID,
                               font="arial 14", state=DISABLED, command=self.show_student)
        self.show_btn.place(x=25, y=230)

        self.export_btn = Button(self.left_panel, text="Export Student", width=15, height=2, cursor="hand2", relief=SOLID,
                                 font="arial 14", state=DISABLED, command=self.export_data)
        self.export_btn.place(x=210, y=230)

        Label(self.left_panel, bg="white").place(
            x=20, y=310, width=360, height=1)

        Button(self.left_panel, text="Connect to Database", width=31, height=2, cursor="hand2", relief=SOLID, bg="#e4f0f4",
               font="arial 14", command=self.create_toplevel).place(x=27, y=330)

        Label(self.left_panel, bg="white").place(
            x=20, y=410, width=360, height=1)

        Button(self.left_panel, text="Exit", width=28, height=2, cursor="hand2", relief=SOLID, bg="#F9E31E",
               font="monospace 14 bold", command=self.out).place(x=27, y=430)

    def create_right_widgets(self):
        self.right_panel = Frame(self.home_frame, bg="white")
        self.right_panel.place(x=470, y=80, width=780,
                               height=600)

        style = ttk.Style()
        style.theme_use("clam")  # ensure header colors work

        style.configure("Treeview",
                        font=("Arial", 14),
                        rowheight=30,
                        background="white",
                        foreground="black",
                        fieldbackground="white")

        style.configure("Treeview.Heading",
                        font=("Arial", 16, 'bold'),
                        background="#46636d",
                        foreground="white")

        scrollbar_X = Scrollbar(
            self.right_panel, orient=HORIZONTAL, bg="white", troughcolor="black")
        scrollbar_Y = Scrollbar(
            self.right_panel, orient=VERTICAL, bg="white", troughcolor="black")

        self.student_table = ttk.Treeview(
            self.right_panel,
            cursor="hand2",
            columns=('Id', 'Name', 'Gender', 'D.O.B', 'Mobile Number',
                     'Email', 'Address', 'Added Date', 'Added Time'),
            xscrollcommand=scrollbar_X.set,
            yscrollcommand=scrollbar_Y.set)

        scrollbar_X.config(command=self.student_table.xview)
        scrollbar_Y.config(command=self.student_table.yview)
        scrollbar_X.pack(side=BOTTOM, fill=X)
        scrollbar_Y.pack(side=RIGHT, fill=Y)
        self.student_table.pack(fill=BOTH, expand=1)

        for col in self.student_table["columns"]:
            self.student_table.heading(
                col, text=col, anchor="center")  # header
            self.student_table.column(col, anchor="center")  # data

        self.student_table.config(show="headings")

    def logout(self):
        res = messagebox.askyesno("Logout", "Do you really want to Logout?")
        if res:
            self.home_frame.destroy()
            messagebox.showinfo("Student Management", "Logout Sucessfully")
            from login import StudentManagementApp
            StudentManagementApp(self.root)

    def out(self):
        try:
            res = messagebox.askyesno('Exit', 'Are you sure you want to exit')
            if res:
                self.root.destroy()
        except Exception as e:
            messagebox.showerror('Exit', f'{e}')

    def refresh_student_table(self):
        # Clear current Treeview
        for item in self.student_table.get_children():
            self.student_table.delete(item)

        # Fetch latest data from DB
        ob = studentDB()
        self.result = ob.show_all_students()  # You need to implement this in studentDB
        if isinstance(self.result, str):
            messagebox.showerror("DB Error", self.result)
            return

        # Insert fresh data
        for row in self.result:
            self.student_table.insert("", END, values=row)

    def delete_student(self):
        try:
            indexing = self.student_table.focus()
            # print(indexing)
            content = self.student_table.item(indexing)
            # print(content)
            content_id = content['values'][0]

            # print(content_id)
            ob = studentDB()
            res = ob.delete_student(content_id)

            if res is True:
                messagebox.showinfo("Success", "Data Deleted SucessFully")
            else:
                messagebox.showerror(
                    "Unsuccess", f"Can't Delete the data:\n{res}")

            # Refresh Treeview with latest data from DB
            self.refresh_student_table()

        except Exception as e:
            messagebox.showerror("unsuccess", f"Can't Delete due to \n{e}")

    def update_student(self):
        def update():
            # Collect data from entries
            student_id = id_entry.get().strip()
            name = name_entry.get().strip()
            gender = gender_var.get().strip()
            dob = dob_entry.get().strip()
            mobile = mobile_entry.get().strip()
            email = email_entry.get().strip()
            address = address_text.get("1.0", "end").strip()

            # Validation
            if not (student_id and name and gender and dob and mobile and email and address):
                messagebox.showerror(
                    "Error", "All fields are required!", parent=update_window)
                return

            # Update DB
            db = studentDB()
            res = db.update_student(
                student_id, name, gender, dob, mobile, email, address)
            db.cursor.close()
            db.conn.close()

            if res is True:
                messagebox.showinfo(
                    "Success", "Student updated successfully!", parent=update_window)
                update_window.destroy()
                self.refresh_student_table()
            else:
                messagebox.showerror(
                    "Error", f"Failed to update:\n{res}", parent=update_window)

        update_window = Toplevel(bg="white")
        update_window.title("Update Student")
        update_window.geometry("+50+50")
        update_window.resizable(0, 0)
        update_window.grab_set()

        # Labels and entries
        Label(update_window, text="Id", font="Arial 14 bold", bg="white").grid(
            row=0, column=0, padx=20, pady=10, sticky=W)
        id_entry = Entry(update_window, font="Arial 14",
                         width=25, relief=SOLID)
        id_entry.grid(row=0, column=1, padx=20, pady=10)

        Label(update_window, text="Name", font="Arial 14 bold", bg="white").grid(
            row=1, column=0, padx=20, pady=10, sticky=W)
        name_entry = Entry(update_window, font="Arial 14",
                           width=25, relief=SOLID)
        name_entry.grid(row=1, column=1, padx=20, pady=10)

        Label(update_window, text="Gender", font="Arial 14 bold", bg="white").grid(
            row=2, column=0, padx=20, pady=10, sticky=W)
        gender_var = StringVar()
        gender_box = ttk.Combobox(update_window, textvariable=gender_var, font="Arial 14",
                                  values=["Male", "Female", "Other"], state="readonly", width=23)
        gender_box.grid(row=2, column=1, padx=20, pady=10)

        Label(update_window, text="D.O.B (YYYY-MM-DD)", font="Arial 14 bold",
              bg="white").grid(row=3, column=0, padx=20, pady=10, sticky=W)
        dob_entry = Entry(update_window, font="Arial 14",
                          width=25, relief=SOLID)
        dob_entry.grid(row=3, column=1, padx=20, pady=10)

        Label(update_window, text="Mobile Number", font="Arial 14 bold",
              bg="white").grid(row=4, column=0, padx=20, pady=10, sticky=W)
        mobile_entry = Entry(update_window, font="Arial 14",
                             width=25, relief=SOLID)
        mobile_entry.grid(row=4, column=1, padx=20, pady=10)

        Label(update_window, text="Email", font="Arial 14 bold", bg="white").grid(
            row=5, column=0, padx=20, pady=10, sticky=W)
        email_entry = Entry(update_window, font="Arial 14",
                            width=25, relief=SOLID)
        email_entry.grid(row=5, column=1, padx=20, pady=10)

        Label(update_window, text="Address", font="Arial 14 bold", bg="white").grid(
            row=6, column=0, padx=20, pady=10, sticky=W)
        address_text = Text(update_window, font="Arial 14",
                            width=25, height=5, relief=SOLID)
        address_text.grid(row=6, column=1, padx=20, pady=10)

        Button(update_window, text="Update Student", font="Arial 14 bold",
               bg="Dodgerblue", command=update).grid(row=7, columnspan=2, pady=10)

        # --- Prefill data from selected record ---
        try:
            indexing = self.student_table.focus()
            content = self.student_table.item(indexing)
            listdata = content['values']

            if not listdata:
                messagebox.showwarning(
                    'Warning', 'Please select a record to update.')
                update_window.destroy()
                return

            id_entry.insert(0, listdata[0])
            name_entry.insert(0, listdata[1])
            gender_var.set(listdata[2])
            dob_entry.insert(0, listdata[3])
            mobile_entry.insert(0, listdata[4])
            email_entry.insert(0, listdata[5])
            address_text.insert("1.0", listdata[6])

        except Exception as e:
            messagebox.showwarning('Error', f'Invalid Operation\n{e}')

    def show_student(self):
        try:
            db = studentDB()
            students = db.show()  # Call the DB show method
            db.cursor.close()
            db.conn.close()

            if isinstance(students, str):
                messagebox.showerror(
                    "Error", f"Failed to fetch data:\n{students}")
                return

            # Clear Treeview first
            for item in self.student_table.get_children():
                self.student_table.delete(item)

            # Insert records into Treeview
            for student in students:
                self.student_table.insert("", END, values=student)

        except Exception as e:
            messagebox.showerror("Error", f"Something went wrong:\n{e}")

    def export_data(self):
        try:
            # Fetch all data from the Treeview
            data = []
            for row_id in self.student_table.get_children():
                row = self.student_table.item(row_id)['values']
                data.append(row)

            if not data:
                messagebox.showwarning("No Data", "No student data to export!")
                return

            # Create a DataFrame
            columns = ['Id', 'Name', 'Gender', 'D.O.B', 'Mobile Number',
                       'Email', 'Address', 'Added Date', 'Added Time']
            df = pd.DataFrame(data, columns=columns)

            # Ask user where to save the CSV
            file_path = filedialog.asksaveasfilename(defaultextension=".csv",
                                                     filetypes=[
                                                         ("CSV files", "*.csv")],
                                                     title="Save as")
            if not file_path:
                return  # User cancelled

            # Save CSV
            df.to_csv(file_path, index=False)
            messagebox.showinfo(
                "Success", f"Data exported successfully to:\n{file_path}")

        except Exception as e:
            messagebox.showerror("Error", f"Failed to export data:\n{e}")


if __name__ == "__main__":
    root = Tk()
    ob = Home(root)
    root.mainloop()
