from tkinter import *
from tkinter import ttk
import pymysql
import pymysql.cursors
import os
from tkinter import messagebox
from datetime import datetime, timedelta
from PIL import Image, ImageTk

win = Tk()
win.title("Library Management System")
win.attributes("-fullscreen", True)
win.bind("<Escape>", lambda e: win.destroy())

def student_detail():
    stu_win = Toplevel()
    stu_win.title("Student Detials")
    stu_win.attributes("-fullscreen", True)
    stu_win.bind("<Escape>", lambda e: stu_win.destroy())

    def fetch():
        rollno_val = rollno.get().strip()
        if not rollno_val:
            messagebox.showerror("Error", "Enter Roll Number to fetch details")
            return
        try:
            conn = pymysql.connect(host = 'localhost', user = 'root', password = '', db = 'deepika3')
            a = conn.cursor()

            #Check if customer exists
            a.execute("SELECT name, father_name, contact, dob, branch, fine FROM students WHERE roll_no = %s", (rollno_val,))
            row = a.fetchone()
            
            if not row:
                messagebox.showinfo("Info", "Student not found.")
                return
            stu_name.set(row[0])
            fath_name.set(row[1])
            cont.set(row[2])
            dob.set(row[3])
            branch.set(row[4])
            fine.set(row[5])
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to fetch student: {e}")
        finally:
            if conn:
                conn.close()
            
    def delete():
        rollno_val = rollno.get().strip()
        if not rollno_val:
            messagebox.showerror("Error", "Enter Roll Number to fetch details")
            return

        #Confirm deletion
        if not messagebox.askyesno("Confirm",f"Are you sure you want to delete student with Roll number {rollno_val}?"):
            return
            
        try:
            conn = pymysql.connect(host = 'localhost', user = 'root', password = '', db = 'deepika3')
            a = conn.cursor()
            a.execute("DELETE FROM students WHERE roll_no = %s", (rollno_val,))
            conn.commit()
            
            if a.rowcount == 0:
                messagebox.showinfo("Info", "No student found with this Roll Number.")
            else:
                messagebox.showinfo("Info", "Student deleted successfully!")
                #Clear the fields after deletion
                rollno.set("")
                stu_name.set("")
                fath_name.set("")
                cont.set("")
                dob.set("")
                branch.set("")
                fine.set("")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to fetch student: {e}")
        finally:
            if conn:
                conn.close()

    def update():
        rollno_val = rollno.get().strip()
        stu_name_val = stu_name.get().strip()
        fath_name_val = fath_name.get().strip()
        cont_val = cont.get().strip()
        dob_val = dob.get().strip()
        branch_val = branch.get().strip()
        fine_val = fine.get().strip()

        #Check for empty fields
        if not (rollno_val and stu_name_val and fath_name_val and cont_val and dob_val and branch_val and fine_val):
            messagebox.showinfo("Info", "All fields must be filled to update.")
            return

        #Valid name fields (letters and spaces only)
        if not stu_name_val.replace(" ", "").isalpha():
            messagebox.showerror("Error", "Student Name must contain only letters.")
            return

        if not fath_name_val.replace(" ", "").isalpha():
            messagebox.showerror("Error", "Father Name must contain only letters.")
            return

        #Valid numeric fields
        if not rollno_val.isdigit():
            messagebox.showerror("Error", "Roll Number must be numeric.")
            return

        if not cont_val.isdigit():
            messagebox.showerror("Error", "Contact must be numeric.")
            return

        try:
            float(fine_val)
        except ValueError:
            messagebox.showerror("Error", "Fine must be numeric.")
            return

        #Validate date (simple YYYY-MM-DD format)
        try:
            datetime.strptime(dob_val, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Error", "D.O.B must be in YYYY-MM-DD format.")
            return

        #Branch can be letters and maybe numbers
        if not branch_val.replace(" ","").isalnum():
            messagebox.showerror("Error", "Branch must be alphanumeric.")
            return

        try:
            conn = pymysql.connect(host = 'localhost', user = 'root', password = '', db = 'deepika3')
            a = conn.cursor()

            if messagebox.askyesno("Confirm",f"Are you sure you want to update this student details?"):
                a.execute("UPDATE students SET name = %s, father_name = %s, contact = %s ,  dob = %s, branch = %s, fine = %s WHERE roll_no = %s", (stu_name_val, fath_name_val, cont_val, dob_val, branch_val, fine_val, rollno_val))
                conn.commit()
                result = a.rowcount

                if result == 0:
                    messagebox.showinfo("Info", "No student found to update.")
                else:
                    messagebox.showinfo("Info", "Student details updated successfully!")
                    
        except Exception as e:
            messagebox.showerror("Error", f"Failed to update Student: {e}")
        finally:
            if conn:
                conn.close()

    #Load the image and convert it into Tkinter
    img = Image.open("background2.jpg")
    img = img.resize((1700,1100))
    bg = ImageTk.PhotoImage(img)

    #Create a label with image and place it behid everything
    background_label = Label(stu_win, image = bg)
    background_label.place(x = 0, y = 0, relwidth = 1, relheight = 1)
    stu_win.bg = bg

    #Heading
    head_frame = Frame(stu_win, height = 150, bg = "#291C0E", bd = 8, relief = RIDGE)
    head_frame.pack(side = TOP, fill = X)

    head_label = Label(stu_win, text = "Student Detials", font = ("Bell MT", 60, "bold"), bg = "#291C0E", fg = "#F2E9DE")
    head_label.place(x = 490, y = 20)

    #Home Button
    home_button = Button(stu_win, text = "Home", font = ("Bell MT", 15, "bold"), bg = "#A0522D", fg = "#FFFFFF", bd = 5, command = lambda: print("Go to Home"))
    home_button.place(x = 30, y = 170)

    #Logout Button
    logout_button = Button(stu_win, text = "logout", font = ("Bell MT", 15, "bold"), bg = "#A0522D", fg = "#FFFFFF", bd = 5, command = stu_win.destroy)
    logout_button.place(x = 1430, y = 170)

    #Content Frame
    content_frame = Frame(stu_win, height = 450, width = 600, bg = "#BEB5A9", bd = 8, relief = RIDGE)
    content_frame.place(x = 465, y = 200)

    #Content Heading
    Label(content_frame, text = "Enter Roll no. to fetch details", font = ("Bell MT", 24, "bold"), bg = "#BEB5A9", fg = "#291C0E").place(x = 75,y = 20)

    #Roll number
    Label(content_frame, text = "Roll Number     : ", font = ("Bell MT", 16, "bold"), bg = "#BEB5A9", fg = "#291C0E").place(x = 50,y = 80)

    rollno = StringVar()
    Entry(content_frame, textvariable = rollno, font = ("Bell MT", 14)).place(x = 230, y = 85, width = 250)

    #fetch Button
    Button(content_frame, text = "fetch", command = fetch, font = ("Bell MT", 9, "bold"), bg = "#8B0000", fg = "#FFFFFF").place(x = 500, y = 85)
    
    #Student Name
    Label(content_frame, text = "Student Name   : ", font = ("Bell MT", 16, "bold"), bg = "#BEB5A9", fg = "#291C0E").place(x = 50,y = 120)

    stu_name = StringVar()
    Entry(content_frame, textvariable = stu_name, font = ("Bell MT", 14)).place(x = 230, y = 125, width = 250)
    
    #Father Name
    Label(content_frame, text = "Father Name    : ", font = ("Bell MT", 16, "bold"), bg = "#BEB5A9", fg = "#291C0E").place(x = 49,y = 160)

    fath_name = StringVar()
    Entry(content_frame, textvariable = fath_name, font = ("Bell MT", 14)).place(x = 230, y = 165, width = 250)

    #Contact
    Label(content_frame, text = "Contact            : ", font = ("Bell MT", 16, "bold"), bg = "#BEB5A9", fg = "#291C0E").place(x = 50,y = 200)

    cont = StringVar()
    Entry(content_frame, textvariable = cont, font = ("Bell MT", 14)).place(x = 230, y = 205, width = 250)

    #D.O.B
    Label(content_frame, text = "D.O.B               : ", font = ("Bell MT", 16, "bold"), bg = "#BEB5A9", fg = "#291C0E").place(x = 50,y = 240)

    dob = StringVar()
    Entry(content_frame, textvariable = dob, font = ("Bell MT", 14)).place(x = 230, y = 245, width = 250)

    #Branch
    Label(content_frame, text = "Branch              : ", font = ("Bell MT", 16, "bold"), bg = "#BEB5A9", fg = "#291C0E").place(x = 50,y = 280)

    branch = StringVar()
    Entry(content_frame, textvariable = branch, font = ("Bell MT", 14)).place(x = 230, y = 285, width = 250)

    #Fine
    Label(content_frame, text = "Fine                  : ", font = ("Bell MT", 16, "bold"), bg = "#BEB5A9", fg = "#291C0E").place(x = 50,y = 320)

    fine = StringVar()
    Entry(content_frame, textvariable = fine, font = ("Bell MT", 14)).place(x = 230, y = 325, width = 250)

    #Delete Button
    Button(content_frame, text = "Delete", command = delete, font = ("Bell MT", 11, "bold"), bg = "#8B0000", fg = "#FFFFFF").place(x = 40, y = 370)

    #Update Button
    Button(content_frame, text = "Update", command = update, font = ("Bell MT", 11, "bold"), bg = "#8B0000", fg = "#FFFFFF").place(x = 280, y = 370)

def add_student():
    add_stu_win = Toplevel()
    add_stu_win.title("Add Student")
    add_stu_win.attributes("-fullscreen", True)
    add_stu_win.bind("<Escape>", lambda e: add_stu_win.destroy())

    def add():
        rollno_val = rollno.get().strip()
        stu_name_val = stu_name.get().strip()
        fath_name_val = fath_name.get().strip()
        cont_val = cont.get().strip()
        dob_val = dob.get().strip()
        branch_val = branch.get().strip()

        #Check for empty fields
        if not (rollno_val and stu_name_val and fath_name_val and cont_val and dob_val and branch_val):
            messagebox.showinfo("Info", "All fields must be filled to add.")
            return

        #Valid name fields (letters and spaces only)
        if not stu_name_val.replace(" ", "").isalpha():
            messagebox.showerror("Error", "Student Name must contain only letters.")
            return

        if not fath_name_val.replace(" ", "").isalpha():
            messagebox.showerror("Error", "Father Name must contain only letters.")
            return

        #Valid numeric fields
        if not rollno_val.isdigit():
            messagebox.showerror("Error", "Roll Number must be numeric.")
            return

        if not cont_val.isdigit():
            messagebox.showerror("Error", "Contact must be numeric.")
            return
        
        #Validate date (simple YYYY-MM-DD format)
        try:
            datetime.strptime(dob_val, "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Error", "D.O.B must be in YYYY-MM-DD format.")
            return
        
        #Branch can be letters and maybe numbers
        if not branch_val.replace(" ","").isalnum():
            messagebox.showerror("Error", "Branch must be alphanumeric.")
            return

        if not messagebox.askyesno("Confirm", "Are you sure you want to add this student?"):
            return
        
        try:
            conn = pymysql.connect(host = 'localhost', user = 'root', password = '', db = 'deepika3')
            a = conn.cursor()

            #Check if roll number already exists
            a.execute("SELECT roll_no FROM students WHERE roll_no = %s", (rollno_val,))
            if a.fetchone():
                messagebox.showerror("Error", "Roll number already exists.")
                return

            #Insert student
            a.execute("INSERT INTO students (roll_no, name, father_name, contact,  dob, branch, fine) VALUES(%s, %s, %s, %s, %s, %s, %s)", (rollno_val, stu_name_val, fath_name_val, cont_val, dob_val, branch_val, 0))
            conn.commit()
            messagebox.showinfo("Success", "Student added successfully!")

            #Clear the fields after deletion
            rollno.set("")
            stu_name.set("")
            fath_name.set("")
            cont.set("")
            dob.set("")
            branch.set("")

        except Exception as e:
            messagebox.showerror("Error", f"Failed to add Student: {e}")
        finally:
            if conn:
                conn.close()
            
    #Load the image and convert it into Tkinter
    img = Image.open("background2.jpg")
    img = img.resize((1700,1100))
    bg = ImageTk.PhotoImage(img)

    #Create a label with image and place it behid everything
    background_label = Label(add_stu_win, image = bg)
    background_label.place(x = 0, y = 0, relwidth = 1, relheight = 1)
    add_stu_win.bg = bg

    #Heading
    head_frame = Frame(add_stu_win, height = 150, bg = "#291C0E", bd = 8, relief = RIDGE)
    head_frame.pack(side = TOP, fill = X)

    head_label = Label(add_stu_win, text = "Add Student", font = ("Bell MT", 60, "bold"), bg = "#291C0E", fg = "#F2E9DE")
    head_label.place(x = 550, y = 20)

    #Home Button
    home_button = Button(add_stu_win, text = "Home", font = ("Bell MT", 15, "bold"), bg = "#A0522D", fg = "#FFFFFF", bd = 5, command = lambda: print("Go to Home"))
    home_button.place(x = 30, y = 170)

    #Logout Button
    logout_button = Button(add_stu_win, text = "logout", font = ("Bell MT", 15, "bold"), bg = "#A0522D", fg = "#FFFFFF", bd = 5, command = add_stu_win.destroy)
    logout_button.place(x = 1430, y = 170)

    #Content Frame
    content_frame = Frame(add_stu_win, height = 400, width = 600, bg = "#BEB5A9", bd = 8, relief = RIDGE)
    content_frame.place(x = 465, y = 200)

    #Content Heading
    Label(content_frame, text = "Fill all the fields to add student", font = ("Bell MT", 24, "bold"), bg = "#BEB5A9", fg = "#291C0E").place(x = 65,y = 20)

    #Roll number
    Label(content_frame, text = "Roll Number     : ", font = ("Bell MT", 16, "bold"), bg = "#BEB5A9", fg = "#291C0E").place(x = 50,y = 80)

    rollno = StringVar()
    Entry(content_frame, textvariable = rollno, font = ("Bell MT", 14)).place(x = 230, y = 85, width = 250)

    #Student Name
    Label(content_frame, text = "Student Name   : ", font = ("Bell MT", 16, "bold"), bg = "#BEB5A9", fg = "#291C0E").place(x = 50,y = 120)

    stu_name = StringVar()
    Entry(content_frame, textvariable = stu_name, font = ("Bell MT", 14)).place(x = 230, y = 125, width = 250)
    
    #Father Name
    Label(content_frame, text = "Father Name    : ", font = ("Bell MT", 16, "bold"), bg = "#BEB5A9", fg = "#291C0E").place(x = 49,y = 160)

    fath_name = StringVar()
    Entry(content_frame, textvariable = fath_name, font = ("Bell MT", 14)).place(x = 230, y = 165, width = 250)

    #Contact
    Label(content_frame, text = "Contact            : ", font = ("Bell MT", 16, "bold"), bg = "#BEB5A9", fg = "#291C0E").place(x = 50,y = 200)

    cont = StringVar()
    Entry(content_frame, textvariable = cont, font = ("Bell MT", 14)).place(x = 230, y = 205, width = 250)

    #D.O.B
    Label(content_frame, text = "D.O.B               : ", font = ("Bell MT", 16, "bold"), bg = "#BEB5A9", fg = "#291C0E").place(x = 50,y = 240)

    dob = StringVar()
    Entry(content_frame, textvariable = dob, font = ("Bell MT", 14)).place(x = 230, y = 245, width = 250)

    #Branch
    Label(content_frame, text = "Branch              : ", font = ("Bell MT", 16, "bold"), bg = "#BEB5A9", fg = "#291C0E").place(x = 50,y = 280)

    branch = StringVar()
    Entry(content_frame, textvariable = branch, font = ("Bell MT", 14)).place(x = 230, y = 285, width = 250)

    #Submit Button
    Button(content_frame, text = "Submit", command = add, font = ("Bell MT", 12, "bold"), bg = "#8B0000", fg = "#FFFFFF").place(x = 330, y = 330)

def issue_book():
    is_book_win = Toplevel()
    is_book_win.title("Issue Book")
    is_book_win.attributes("-fullscreen", True)
    is_book_win.bind("<Escape>", lambda e: is_book_win.destroy())

    def issue():
        rollno_val = rollno.get().strip()
        book_name_val = book_name.get().strip()
        isbn_val = isbn.get().strip()

        #Check for empty fields
        if not (rollno_val and book_name_val and isbn_val):
            messagebox.showinfo("Info", "All fields must be filled to issue the book.")
            return

        try:
            conn = pymysql.connect(host = 'localhost', user = 'root', password = '', db = 'deepika3')
            a = conn.cursor()

            #Check if roll number exists
            a.execute("SELECT roll_no FROM students WHERE roll_no = %s", (rollno_val,))
            if not a.fetchone():
                messagebox.showerror("Error", "Roll number does not exist.")
                return

            #Get book_id + quantity
            a.execute("SELECT book_id, quantity FROM books WHERE book_name = %s AND isbn = %s", (book_name_val, isbn_val))
            book = a.fetchone()

            if not book:
                messagebox.showerror("Error", "book does not exist.")
                return

            book_id = book[0]
            quantity = book[1]

            if quantity <= 0:
                messagebox.showinfo("Info", "No books available.")
                return

            #Dates
            issue_date_val = datetime.now()
            last_date_val = issue_date_val + timedelta(days = 14)

            #Insert
            a.execute("INSERT INTO issued_books (roll_no, book_id, issue_date, last_date, return_date) VALUES(%s, %s, %s, %s, %s)", (rollno_val, book_id, issue_date_val, last_date_val, None))

            #Update quantity
            a.execute("UPDATE books SET quantity = quantity - 1 WHERE book_id = %s", (book_id,))

            conn.commit()
            messagebox.showinfo("Success", "Book issued successfylly!")
            #Clear fields
            rollno.set("")
            book_name.set("")
            isbn.set("")

        except Exception as e:
            messagebox.showerror("Error", f"Failed to issue book: {e}")
        finally:
            if conn:
                conn.close()
        
    #Load the image and convert it into Tkinter
    img = Image.open("background2.jpg")
    img = img.resize((1700,1100))
    bg = ImageTk.PhotoImage(img)

    #Create a label with image and place it behid everything
    background_label = Label(is_book_win, image = bg)
    background_label.place(x = 0, y = 0, relwidth = 1, relheight = 1)
    is_book_win.bg = bg

    #Heading
    head_frame = Frame(is_book_win, height = 150, bg = "#291C0E", bd = 8, relief = RIDGE)
    head_frame.pack(side = TOP, fill = X)

    head_label = Label(is_book_win, text = "Issue Book", font = ("Bell MT", 60, "bold"), bg = "#291C0E", fg = "#F2E9DE")
    head_label.place(x = 570, y = 20)

    #Home Button
    home_button = Button(is_book_win, text = "Home", font = ("Bell MT", 15, "bold"), bg = "#A0522D", fg = "#FFFFFF", bd = 5, command = lambda: print("Go to Home"))
    home_button.place(x = 30, y = 170)

    #Logout Button
    logout_button = Button(is_book_win, text = "logout", font = ("Bell MT", 15, "bold"), bg = "#A0522D", fg = "#FFFFFF", bd = 5, command = is_book_win.destroy)
    logout_button.place(x = 1430, y = 170)

    #Content Frame
    content_frame = Frame(is_book_win, height = 280, width = 600, bg = "#BEB5A9", bd = 8, relief = RIDGE)
    content_frame.place(x = 465, y = 200)

    #Content Heading
    Label(content_frame, text = "Complete all fields to issue the book", font = ("Bell MT", 22, "bold"), bg = "#BEB5A9", fg = "#291C0E").place(x = 50, y = 20)

    #Roll number
    Label(content_frame, text = "Roll Number     : ", font = ("Bell MT", 16, "bold"), bg = "#BEB5A9", fg = "#291C0E").place(x = 50,y = 80)

    rollno = StringVar()
    Entry(content_frame, textvariable = rollno, font = ("Bell MT", 14)).place(x = 230, y = 85, width = 250)

    #Book Name
    Label(content_frame, text = "Book Name       : ", font = ("Bell MT", 16, "bold"), bg = "#BEB5A9", fg = "#291C0E").place(x = 50,y = 120)

    book_name = StringVar()
    Entry(content_frame, textvariable = book_name, font = ("Bell MT", 14)).place(x = 230, y = 125, width = 250)
    
    #ISBN
    Label(content_frame, text = "ISBN                : ", font = ("Bell MT", 16, "bold"), bg = "#BEB5A9", fg = "#291C0E").place(x = 52,y = 160)

    isbn = StringVar()
    Entry(content_frame, textvariable = isbn, font = ("Bell MT", 14)).place(x = 230, y = 165, width = 250)

    #Issue Button
    Button(content_frame, text = "Issue", command = issue, font = ("Bell MT", 12, "bold"), bg = "#8B0000", fg = "#FFFFFF").place(x = 330, y = 210)

        
def return_book():
    re_book_win = Toplevel()
    re_book_win.title("Return Book")
    re_book_win.attributes("-fullscreen", True)
    re_book_win.bind("<Escape>", lambda e: re_book_win.destroy())


    def return_b():
        rollno_val = rollno.get().strip()
        isbn_val = isbn.get().strip()

        #Check for empty fields
        if not (rollno_val and isbn_val):
            messagebox.showinfo("Info", "All fields must be filled to return the book.")
            return

        try:
            conn = pymysql.connect(host = 'localhost', user = 'root', password = '', db = 'deepika3')
            a = conn.cursor()

            #Check if roll number exists
            a.execute("SELECT roll_no FROM students WHERE roll_no = %s", (rollno_val,))
            if not a.fetchone():
                messagebox.showerror("Error", "Roll number does not exist.")
                return

            #get book_id from books using isbn
            a.execute("SELECT book_id FROM books WHERE isbn = %s", (isbn_val,))
            book = a.fetchone()

            if not book:
                messagebox.showerror("Error", "Invalid ISBN")
                return

            book_id = book[0]

            #Get issued book record
            a.execute("SELECT transaction_id, issue_date FROM issued_books WHERE roll_no = %s AND book_id = %s AND return_date IS NULL", (rollno_val, book_id))
            record = a.fetchone()

            if not record:
                messagebox.showerror("Error", "No issued book found.")
                return

            transaction_id = record[0]
            issue_date = record[1]

            return_date_val = datetime.now()

            days_used = (return_date_val - issue_date).days
            fine_val = 0

            if days_used > 14:
                fine_val = (days_used - 14) * 10

            #Update issued_books
            a.execute("UPDATE issued_books SET return_date = %s WHERE transaction_id = %s", (return_date_val, transaction_id))

            #Update student fine
            a.execute("UPDATE students SET fine = fine + %s WHERE roll_no = %s", (fine_val, rollno_val))

            #Increase book quantity
            a.execute("UPDATE books SET quantity = quantity + 1 WHERE book_id = %s", (book_id,))

            conn.commit()
            messagebox.showinfo("Success", f"Book return successfully!\nFine: {fine_val}")
            
            #Clear fields
            rollno.set("")
            isbn.set("")

        except Exception as e:
            messagebox.showerror("Error", f"Failed to return book: {e}")
        finally:
            if conn:
                conn.close()
        
    #Load the image and convert it into Tkinter
    img = Image.open("background2.jpg")
    img = img.resize((1700,1100))
    bg = ImageTk.PhotoImage(img)

    #Create a label with image and place it behid everything
    background_label = Label(re_book_win, image = bg)
    background_label.place(x = 0, y = 0, relwidth = 1, relheight = 1)
    re_book_win.bg = bg

    #Heading
    head_frame = Frame(re_book_win, height = 150, bg = "#291C0E", bd = 8, relief = RIDGE)
    head_frame.pack(side = TOP, fill = X)

    head_label = Label(re_book_win, text = "Return Book", font = ("Bell MT", 60, "bold"), bg = "#291C0E", fg = "#F2E9DE")
    head_label.place(x = 540, y = 20)

    #Home Button
    home_button = Button(re_book_win, text = "Home", font = ("Bell MT", 15, "bold"), bg = "#A0522D", fg = "#FFFFFF", bd = 5, command = lambda: print("Go to Home"))
    home_button.place(x = 30, y = 170)

    #Logout Button
    logout_button = Button(re_book_win, text = "logout", font = ("Bell MT", 15, "bold"), bg = "#A0522D", fg = "#FFFFFF", bd = 5, command = re_book_win.destroy)
    logout_button.place(x = 1430, y = 170)

    #Content Frame
    content_frame = Frame(re_book_win, height = 240, width = 600, bg = "#BEB5A9", bd = 8, relief = RIDGE)
    content_frame.place(x = 465, y = 200)

    #Content Heading
    Label(content_frame, text = "Complete all fields to return the book", font = ("Bell MT", 22, "bold"), bg = "#BEB5A9", fg = "#291C0E").place(x = 50, y = 20)

    #Roll number
    Label(content_frame, text = "Roll Number     : ", font = ("Bell MT", 16, "bold"), bg = "#BEB5A9", fg = "#291C0E").place(x = 50,y = 80)

    rollno = StringVar()
    Entry(content_frame, textvariable = rollno, font = ("Bell MT", 14)).place(x = 230, y = 85, width = 250)

    #ISBN
    Label(content_frame, text = "ISBN                : ", font = ("Bell MT", 16, "bold"), bg = "#BEB5A9", fg = "#291C0E").place(x = 50,y = 120)

    isbn = StringVar()
    Entry(content_frame, textvariable = isbn, font = ("Bell MT", 14)).place(x = 230, y = 125, width = 250)

    #Return Button
    Button(content_frame, text = "Return", command = return_b, font = ("Bell MT", 12, "bold"), bg = "#8B0000", fg = "#FFFFFF").place(x = 330, y = 170)


def all_stu_detail():
    all_stu_win = Toplevel()
    all_stu_win.title("All Student Details")
    all_stu_win.attributes("-fullscreen", True)
    all_stu_win.bind("<Escape>", lambda e: all_stu_win.destroy())

    def fetch_data():
        try:
            conn = pymysql.connect(host = 'localhost', user = 'root', password = '', db = 'deepika3')
            a = conn.cursor()

            a.execute("SELECT roll_no, name, father_name, contact, dob, branch, fine FROM students")
            rows = a.fetchall()

            #Clear old data
            for i in tree.get_children():
                tree.delete(i)

            for row in rows:
                tree.insert("", END, values = row)
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to fetch data: {e}")
        finally:
            if conn:
                conn.close()

    #Load the image and convert it into Tkinter
    img = Image.open("background2.jpg")
    img = img.resize((1700,1100))
    bg = ImageTk.PhotoImage(img)

    #Create a label with image and place it behid everything
    background_label = Label(all_stu_win, image = bg)
    background_label.place(x = 0, y = 0, relwidth = 1, relheight = 1)
    all_stu_win.bg = bg

    #Heading
    head_frame = Frame(all_stu_win, height = 150, bg = "#291C0E", bd = 8, relief = RIDGE)
    head_frame.pack(side = TOP, fill = X)

    head_label = Label(all_stu_win, text = "All Student Details", font = ("Bell MT", 60, "bold"), bg = "#291C0E", fg = "#F2E9DE")
    head_label.place(x = 450, y = 20)


    #Home Button
    home_button = Button(all_stu_win, text = "Home", font = ("Bell MT", 15, "bold"), bg = "#A0522D", fg = "#FFFFFF", bd = 5, command = lambda: print("Go to Home"))
    home_button.place(x = 30, y = 170)

    #Logout Button
    logout_button = Button(all_stu_win, text = "logout", font = ("Bell MT", 15, "bold"), bg = "#A0522D", fg = "#FFFFFF", bd = 5, command = all_stu_win.destroy)
    logout_button.place(x = 1430, y = 170)

    #Content Frame
    content_frame = Frame(all_stu_win, height = 700, width = 1000, bg = "#BEB5A9", bd = 8, relief = RIDGE)
    content_frame.place(x = 200, y = 200)

    #style
    style = ttk.Style()
    style.configure("Treeview.Heading", font = ("Bell MT", 17, "bold"))
    style.configure("Treeview", font = ("Bell MT", 14))

    #Treeview table

    scroll_x = Scrollbar(content_frame, orient = HORIZONTAL)
    scroll_y = Scrollbar(content_frame, orient = VERTICAL)

    tree = ttk.Treeview(content_frame, columns = ("roll", "name", "father", "contact", "dob", "branch", "fine"), xscrollcommand = scroll_x.set, yscrollcommand = scroll_y.set)

    scroll_x.config(command = tree.xview)
    scroll_y.config(command = tree.yview)

    scroll_x.pack(side = BOTTOM, fill = X)
    scroll_y.pack(side = RIGHT, fill = Y)

    tree.pack(fill = BOTH, expand = 1)

    tree.heading("roll", text = "Roll No.")
    tree.heading("name", text = "Name")
    tree.heading("father", text = "Father Name")
    tree.heading("contact", text = "Contact")
    tree.heading("dob", text = "D.O.B")
    tree.heading("branch", text = "Branch")
    tree.heading("fine", text = "Fine")

    tree["show"] = "headings"

    tree.column("roll", width = 130, anchor = "center")
    tree.column("name", width = 170, anchor = "center")
    tree.column("father", width = 220, anchor = "center")
    tree.column("contact", width = 170, anchor = "center")
    tree.column("dob", width = 140, anchor = "center")
    tree.column("branch", width = 140, anchor = "center")
    tree.column("fine", width = 130, anchor = "center")

    #Refresh Button
    Button(all_stu_win, text = "Refresh Data", font = ("Bell MT", 12, "bold"), bg = "#8B0000", fg = "white", command = fetch_data).place(x = 700, y = 480)
    
    
def all_book_detail():
    all_book_win = Toplevel()
    all_book_win.title("All Book Details")
    all_book_win.attributes("-fullscreen", True)
    all_book_win.bind("<Escape>", lambda e: all_book_win.destroy())

    def fetch_data():
        try:
            conn = pymysql.connect(host = 'localhost', user = 'root', password = '', db = 'deepika3')
            a = conn.cursor()

            a.execute("SELECT book_id, book_name, isbn, quantity FROM books")
            rows = a.fetchall()

            #Clear old data
            for i in tree.get_children():
                tree.delete(i)

            for row in rows:
                tree.insert("", END, values = row)
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to fetch data: {e}")
        finally:
            if conn:
                conn.close()

    #Load the image and convert it into Tkinter
    img = Image.open("background2.jpg")
    img = img.resize((1700,1100))
    bg = ImageTk.PhotoImage(img)

    #Create a label with image and place it behid everything
    background_label = Label(all_book_win, image = bg)
    background_label.place(x = 0, y = 0, relwidth = 1, relheight = 1)
    all_book_win.bg = bg

    #Heading
    head_frame = Frame(all_book_win, height = 150, bg = "#291C0E", bd = 8, relief = RIDGE)
    head_frame.pack(side = TOP, fill = X)

    head_label = Label(all_book_win, text = "All Book Details", font = ("Bell MT", 60, "bold"), bg = "#291C0E", fg = "#F2E9DE")
    head_label.place(x = 480, y = 20)


    #Home Button
    home_button = Button(all_book_win, text = "Home", font = ("Bell MT", 15, "bold"), bg = "#A0522D", fg = "#FFFFFF", bd = 5, command = lambda: print("Go to Home"))
    home_button.place(x = 30, y = 170)

    #Logout Button
    logout_button = Button(all_book_win, text = "logout", font = ("Bell MT", 15, "bold"), bg = "#A0522D", fg = "#FFFFFF", bd = 5, command = all_book_win.destroy)
    logout_button.place(x = 1430, y = 170)

    #Content Frame
    content_frame = Frame(all_book_win, height = 500, width = 1000, bg = "#BEB5A9", bd = 8, relief = RIDGE)
    content_frame.place(x = 340, y = 200)

    #style
    style = ttk.Style()
    style.configure("Treeview.Heading", font = ("Bell MT", 18, "bold"))
    style.configure("Treeview", font = ("Bell MT", 15))

    #Treeview table

    scroll_x = Scrollbar(content_frame, orient = HORIZONTAL)
    scroll_y = Scrollbar(content_frame, orient = VERTICAL)

    tree = ttk.Treeview(content_frame, columns = ("id", "name", "isbn", "quantity"), xscrollcommand = scroll_x.set, yscrollcommand = scroll_y.set)

    scroll_x.config(command = tree.xview)
    scroll_y.config(command = tree.yview)

    scroll_x.pack(side = BOTTOM, fill = X)
    scroll_y.pack(side = RIGHT, fill = Y)

    tree.pack(fill = BOTH, expand = 1)

    tree.heading("id", text = "Book ID")
    tree.heading("name", text = "Book Name")
    tree.heading("isbn", text = "ISBN")
    tree.heading("quantity", text = "Quantity")

    tree["show"] = "headings"

    tree.column("id", width = 150, anchor = "center")
    tree.column("name", width = 300, anchor = "center")
    tree.column("isbn", width = 200, anchor = "center")
    tree.column("quantity", width = 150, anchor = "center")


    #Refresh Button
    Button(all_book_win, text = "Refresh Data", font = ("Bell MT", 12, "bold"), bg = "#8B0000", fg = "white", command = fetch_data).place(x = 700, y = 480)

def add_upd_del():
    add_upd_del_win = Toplevel()
    add_upd_del_win.title("Add/Update/Delete")
    add_upd_del_win.attributes("-fullscreen", True)
    add_upd_del_win.bind("<Escape>", lambda e: add_upd_del_win.destroy())

    def add_book():
        book_name_val = book_name.get().strip()
        isbn_val = isbn.get().strip()
        quantity_val = quantity.get().strip()

        if not(book_name_val and isbn_val and quantity_val):
            messagebox.showinfo("Info", "All fields required.")
            return

        if not quantity_val.isdigit():
            messagebox.showerror("Error", "Quantity must be numeric.")
            return

        try:
            conn = pymysql.connect(host = 'localhost', user = 'root', password = '', db = 'deepika3')
            a = conn.cursor()

            a.execute("INSERT INTO books (book_name, isbn, quantity) VALUES(%s, %s, %s)", (book_name_val, isbn_val, quantity_val))
            conn.commit()
            messagebox.info("Success", "Book added.")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to add book: {e}")
        finally:
            if conn:
                conn.close()

    def upd_book():
        book_name_val = book_name.get().strip()
        isbn_val = isbn.get().strip()
        quantity_val = quantity.get().strip()

        if not isbn_val:
            messagebox.showinfo("Info", "ISBN required.")
            return

        try:
            conn = pymysql.connect(host = 'localhost', user = 'root', password = '', db = 'deepika3')
            a = conn.cursor()

            a.execute("SELECT book_id FROM books WHERE isbn = %s", (isbn_val,))
            if not a.fetchone():
                messagebox.showerror("Error", "Book not found.")
                return

            if book_name_val:
                a.execute("UPDATE books SET book_name = %s WHERE isbn = %s", (book_name_val, isbn_val))

            if quantity_val:
                if not quantity_val.isdigit():
                    messagebox.showerror("Error", "Quantity must be number.")
                    return
                a.execute("UPDATE books SET quantity = %s WHERE isbn = %s", (quantity_val, isbn_val))
            conn.commit()
            messagebox.showinfo("Success", "Book updated.")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to update book: {e}")
        finally:
            if conn:
                conn.close()
        
    def del_book():
        isbn_val = isbn.get().strip()
        
        if not isbn_val:
            messagebox.showinfo("Info", "ISBN required.")
            return

        try:
            conn = pymysql.connect(host = 'localhost', user = 'root', password = '', db = 'deepika3')
            a = conn.cursor()

            a.execute("SELECT book_id FROM books WHERE isbn = %s", (isbn_val,))
            book = a.fetchone()
            
            if not book:
                messagebox.showerror("Error", "Book not found.")
                return

            book_id = book[0]

            #Check if issued
            a.execute("SELECT * FROM issued_bookS WHERE book_id = %s AND return_date IS NULL", (book_id,))
            if a.fetchone():
                messagebox.showinfo("Info", "Book is issued, cannot delete")
                return

            a.execute("DELETE FROM books WHERE book_id = %s", (book_id,))
            conn.commit()

            messagebox.showinfo("Success", "Book deleted.")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to delete book: {e}")
        finally:
            if conn:
                conn.close()


    #Load the image and convert it into Tkinter
    img = Image.open("background2.jpg")
    img = img.resize((1700,1100))
    bg = ImageTk.PhotoImage(img)

    #Create a label with image and place it behid everything
    background_label = Label(add_upd_del_win, image = bg)
    background_label.place(x = 0, y = 0, relwidth = 1, relheight = 1)
    add_upd_del_win.bg = bg

    #Heading
    head_frame = Frame(add_upd_del_win, height = 150, bg = "#291C0E", bd = 8, relief = RIDGE)
    head_frame.pack(side = TOP, fill = X)

    head_label = Label(add_upd_del_win, text = "Add/Update/Delete", font = ("Bell MT", 60, "bold"), bg = "#291C0E", fg = "#F2E9DE")
    head_label.place(x = 400, y = 20)

    #Home Button
    home_button = Button(add_upd_del_win, text = "Home", font = ("Bell MT", 15, "bold"), bg = "#A0522D", fg = "#FFFFFF", bd = 5, command = lambda: print("Go to Home"))
    home_button.place(x = 30, y = 170)

    #Logout Button
    logout_button = Button(add_upd_del_win, text = "logout", font = ("Bell MT", 15, "bold"), bg = "#A0522D", fg = "#FFFFFF", bd = 5, command = add_upd_del_win.destroy)
    logout_button.place(x = 1430, y = 170)

    #Content Frame
    content_frame = Frame(add_upd_del_win, height = 280, width = 600, bg = "#BEB5A9", bd = 8, relief = RIDGE)
    content_frame.place(x = 465, y = 200)

    #Content Heading
    Label(content_frame, text = "Complete all fields to upd/add/del", font = ("Bell MT", 24, "bold"), bg = "#BEB5A9", fg = "#291C0E").place(x = 40, y = 20)

    #Book Name
    Label(content_frame, text = "Book Name       : ", font = ("Bell MT", 16, "bold"), bg = "#BEB5A9", fg = "#291C0E").place(x = 50,y = 80)

    book_name = StringVar()
    Entry(content_frame, textvariable = book_name, font = ("Bell MT", 14)).place(x = 230, y = 85, width = 250)

    #ISBN
    Label(content_frame, text = "ISBN                : ", font = ("Bell MT", 16, "bold"), bg = "#BEB5A9", fg = "#291C0E").place(x = 50,y = 120)

    isbn = StringVar()
    Entry(content_frame, textvariable = isbn, font = ("Bell MT", 14)).place(x = 230, y = 125, width = 250)
    
    #Quantity
    Label(content_frame, text = "Quantity          : ", font = ("Bell MT", 16, "bold"), bg = "#BEB5A9", fg = "#291C0E").place(x = 52,y = 160)

    quantity = StringVar()
    Entry(content_frame, textvariable = quantity, font = ("Bell MT", 14)).place(x = 230, y = 165, width = 250)

    #Update Button
    Button(content_frame, text = "Update", command = upd_book, font = ("Bell MT", 12, "bold"), bg = "#8B0000", fg = "#FFFFFF").place(x = 230, y = 210)

    #Add Button
    Button(content_frame, text = "Add", command = add_book, font = ("Bell MT", 12, "bold"), bg = "#8B0000", fg = "#FFFFFF").place(x = 340, y = 210)

    #Delete Button
    Button(content_frame, text = "Delete", command = del_book, font = ("Bell MT", 12, "bold"), bg = "#8B0000", fg = "#FFFFFF").place(x = 420, y = 210)

#Load the image and convert it into Tkinter
img = Image.open("background1.jpg")
img = img.resize((1700,1100))
bg = ImageTk.PhotoImage(img)

#Create a label with image and place it behid everything
background_label = Label(win, image = bg)
background_label.place(x = 0, y = 0, relwidth = 1, relheight = 1)

#Heading
head_frame = Frame(win, height = 150, bg = "#291C0E", bd = 8, relief = RIDGE)
head_frame.pack(side = TOP, fill = X)

head_label = Label(win, text = "Library Management System", font = ("Bell MT", 60, "bold"), bg = "#291C0E", fg = "#F2E9DE")
head_label.place(x = 270, y = 20)

#Logout button
logout_button = Button(win, text = "logout", font = ("Bell MT", 15, "bold"), bg = "#A0522D", fg = "#FFFFFF", bd = 5, command = win.destroy)
logout_button.place(x = 1430, y = 170)

#Content Frame
content_frame = Frame(win, height = 360, width = 640, bg = "#BEB5A9", bd = 8, relief = RIDGE)
content_frame.place(x = 420, y = 200)

#Buttons
btn1 = Button(content_frame, text = "Student Details",font = ("Bell MT", 17, "bold"), width = 19, bg = "#A0522D", fg = "#FFFFFF", bd = 7, command = student_detail)
btn1.place(x = 20,y = 20)

btn2 = Button(content_frame, text = "Add Student",font = ("Bell MT", 17, "bold"), width = 19, bg = "#A0522D", fg = "#FFFFFF", bd = 7, command = add_student)
btn2.place(x = 320,y = 20)

btn3 = Button(content_frame, text = "Issue Book",font = ("Bell MT", 17, "bold"), width = 19, bg = "#A0522D", fg = "#FFFFFF", bd = 7, command = issue_book)
btn3.place(x = 20,y = 100)

btn4 = Button(content_frame, text = "Return Book",font = ("Bell MT", 17, "bold"), width = 19, bg = "#A0522D", fg = "#FFFFFF", bd = 7, command = return_book)
btn4.place(x = 320,y = 100)

btn5 = Button(content_frame, text = "All Student Details" ,font = ("Bell MT", 17, "bold"), width = 19, bg = "#A0522D", fg = "#FFFFFF", bd = 7, command = all_stu_detail)
btn5.place(x = 20,y = 180)

btn6 = Button(content_frame, text = "All Book Details",font = ("Bell MT", 17, "bold"), width = 19, bg = "#A0522D", fg = "#FFFFFF", bd = 7, command = all_book_detail)
btn6.place(x = 320,y = 180)

btn7 = Button(content_frame, text = "Add/Update/Delete Book",font = ("Bell MT", 17, "bold"), width = 24, bg = "#A0522D", fg = "#FFFFFF", bd = 7, command = add_upd_del)
btn7.place(x = 140,y = 260)
