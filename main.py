import hashlib
import os
import tkinter
from tkinter import ttk
import customtkinter as azi
from tkinter import *
import tkinter.messagebox
import tkinter.simpledialog
from PIL import ImageTk,Image
import database
import pymysql
import config
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter



#LOGIN WINDOW
class Login(azi.CTk):
    def __init__(self):
        super().__init__()
        self.configure(bg="black")
        self.geometry("720x620")

        # LOGIN BACKGROUND
        self.image_login = ImageTk.PhotoImage(Image.open("./assets/login.png"))
        self.label_login_image = azi.CTkLabel(self, image=self.image_login)
        self.label_login_image.pack()

        # FRAME FOR THE LOGIN
        self.frame = azi.CTkFrame(master=self.label_login_image, width=320, height=360, corner_radius=15,
                                  fg_color="#131313", bg_color="#131313")
        self.frame.place(relx=0.5, rely=0.5, anchor=azi.CENTER)

        # LOGIN GUI ELEMENTS
        l2 = azi.CTkLabel(master=self.frame, text="Log into your Account", font=('Century Gothic', 20))
        l2.place(x=50, y=45)
        self.fn = azi.StringVar()
        self.entry1 = azi.CTkEntry(master=self.frame, width=220, placeholder_text='Username', textvariable=self.fn)
        self.entry1.place(x=50, y=110)
        self.ln = azi.StringVar()
        self.entry2 = azi.CTkEntry(master=self.frame, width=220, placeholder_text='Password', show="*", textvariable=self.ln)
        self.entry2.place(x=50, y=155)

        l3 = azi.CTkLabel(master=self.frame, text="Don't have an account? Register", font=('Century Gothic', 12))
        l3.place(x=70, y=215)
        #BUTTONS
        button1 = azi.CTkButton(master=self.frame, width=220, text="Login", command=self.sub, corner_radius=6)
        button1.place(x=50, y=240)
        button2 = azi.CTkButton(master=self.frame, width=220, text="Register", command=self.registerframe, corner_radius=6)
        button2.place(x=50, y=275)

    def registerframe(self):#REGISTER FRAME
        self.register_frame = azi.CTkFrame(self.frame, bg_color="black", height=800, width=1280, fg_color="#131313",
                                           corner_radius=0)
        self.register_frame.place(x=0, y=0)

        # REGISTER GUI ELEMENTS
        l2 = azi.CTkLabel(master=self.register_frame, text="Register your Account", font=('Century Gothic', 20))
        l2.place(x=50, y=45)
        self.fn = azi.StringVar()
        self.entry1 = azi.CTkEntry(master=self.register_frame, width=220, placeholder_text='Username', textvariable=self.fn)
        self.entry1.place(x=50, y=110)
        self.ln = azi.StringVar()
        self.entry2 = azi.CTkEntry(master=self.register_frame, width=220, placeholder_text='Password', show="*",
                              textvariable=self.ln)
        self.entry2.place(x=50, y=155)
        l3 = azi.CTkLabel(master=self.frame, text="Already have an account? Login", font=('Century Gothic', 12))
        l3.place(x=70, y=215)
        #BUTTONS
        button1 = azi.CTkButton(master=self.frame, width=220, text="Login", command=self.loginb, corner_radius=6)
        button1.place(x=50, y=240)
        button2 = azi.CTkButton(master=self.frame, width=220, text="Register", command=self.register, corner_radius=6)
        button2.place(x=50, y=275)


    def loginb(self):#LOGIN FRAME
        self.frame = azi.CTkFrame(master=self.label_login_image, width=320, height=360, corner_radius=15,
                                  fg_color="#131313", bg_color="#131313")
        self.frame.place(relx=0.5, rely=0.5, anchor=azi.CENTER)

        # LOGIN GUI ELEMENTS
        l2 = azi.CTkLabel(master=self.frame, text="Log into your Account", font=('Century Gothic', 20))
        l2.place(x=50, y=45)
        self.fn = azi.StringVar()
        self.entry1 = azi.CTkEntry(master=self.frame, width=220, placeholder_text='Username', textvariable=self.fn)
        self.entry1.place(x=50, y=110)
        self.ln = azi.StringVar()
        self.entry2 = azi.CTkEntry(master=self.frame, width=220, placeholder_text='Password', show="*",
                                   textvariable=self.ln)
        self.entry2.place(x=50, y=155)

        l3 = azi.CTkLabel(master=self.frame, text="Don't have an account? Register", font=('Century Gothic', 12))
        l3.place(x=70, y=215)
        #BUTTONS
        button1 = azi.CTkButton(master=self.frame, width=220, text="Login", command=self.sub, corner_radius=6)
        button1.place(x=50, y=240)
        button2 = azi.CTkButton(master=self.frame, width=220, text="Register", command=self.registerframe,
                                corner_radius=6)
        button2.place(x=50, y=275)
    def register(self):#REGISTER FUNCTION
        hostname = "localhost"
        username = "root"
        passw = ""
        db_name = "products"
        conn = config.get_db_connection()

        cursor = conn.cursor()

        # Check if the user already exists
        existing_user_query = "SELECT * FROM account WHERE BINARY user = %s"
        cursor.execute(existing_user_query, (self.entry1.get(),))
        existing_user = cursor.fetchone()
        x = self.fn.get()
        y = self.ln.get()
        if not x:
            tkinter.messagebox.showerror("ERROR", "Username field is required.")
        elif not y:
            tkinter.messagebox.showerror("ERROR", "Password field is required.")
        else:
            if existing_user:
                tkinter.messagebox.showerror("Error", "User already exists!")
            else:
                insert_query = "INSERT INTO account (user, pass) VALUES (%s,%s)"

                user = self.entry1.get()
                u_pass = self.entry2.get()

                if self.passwordValid(u_pass):
                    # Encrypt or hash the password before storing it in the database
                    hashed_pass = hashlib.sha256(u_pass.encode('utf-8')).hexdigest()

                    try:
                        cursor.execute(insert_query, (user, hashed_pass))
                        conn.commit()
                        tkinter.messagebox.showinfo("Register", "Registered successfully!")
                        self.loginb()
                    except pymysql.Error as e:
                        conn.rollback()
                        tkinter.messagebox.showerror("Error", f"Error during registration: {e}")
                else:
                    tkinter.messagebox.showerror("Invalid",
                                                 "Invalid password\n MUST HAVE UPPERCASE, LOWERCASE, and NUMBERS")

                conn.close()

    def sub(self): # LOGIN FUNCTION
        x = self.fn.get()
        y = self.ln.get()

        if not x:
            tkinter.messagebox.showerror("ERROR", "Username field is required.")
        elif not y:
            tkinter.messagebox.showerror("ERROR", "Password field is required.")
        else:
            conn = config.get_db_connection()
            cursor = conn.cursor()

            query = "SELECT * FROM account WHERE BINARY user = %s"
            cursor.execute(query, (x,))
            result = cursor.fetchone()

            if not result:
                tkinter.messagebox.showerror("ERROR", "Username not found.")
                conn.close()
                return

            # Compare hashed password (ENCRYPT)
            hashed_pass = hashlib.sha256(y.encode('utf-8')).hexdigest()

            if hashed_pass == result[1]:
                tkinter.messagebox.showinfo("SUCCESS", "LOGIN SUCCESS")
                Start()
                self.withdraw()
            else:
                tkinter.messagebox.showerror("ERROR", "WRONG CREDENTIALS")

    def passwordValid(self, string): #password validator
        n = False
        up = False
        low = False

        for char in string:
            if char.isdigit():
                n = True
            elif char.isupper():
                up = True
            else:
                low = True

        if len(string) >= 5 and n and up and low:
            return True
        else:
            return False

#MAIN WINDOW
class Start(azi.CTkToplevel):
    def __init__(self):
        super().__init__()
        self.resizable(False, False)
        self.title("GAMEHAVEN")
        self.geometry("1280x720")
        self.configure(bg_color="black")

        self.font1 = ("Arial",18,"bold")
        self.font2 = ("Arial", 18, "bold")
        self.font3 = ("Arial", 13, "bold")

        # Create a frame for the side navigation menu
        menu_frame = azi.CTkFrame(self, fg_color="#0E0E0E",corner_radius=0)
        menu_frame.place(relx=0, rely=0, relwidth=.1, relheight=1)

        # logo
        logo_immg = ImageTk.PhotoImage(Image.open("assets/log.png"))

        # Display the logo in the menu frame
        logo_label = azi.CTkLabel(menu_frame,text="" ,image=logo_immg, corner_radius=0)
        logo_label.pack(pady=10)

        # 'HOME' button
        self.menu_button_home = azi.CTkButton(menu_frame, text="HOME", width=100, height=50, command=self.home,fg_color="#0E0E0E",hover_color="#5A5A5A",corner_radius=0)
        self.menu_button_home.pack(pady=10)

        # 'MENU' button
        self.menu_button_menu = azi.CTkButton(menu_frame, text="MENU", width=100, height=50, command=self.handle_click,fg_color="#0E0E0E",hover_color="#5A5A5A",corner_radius=0)
        self.menu_button_menu.pack(pady=10)

        # 'INVENTORY' button
        self.menu_button_inventory = azi.CTkButton(menu_frame, text="INVENTORY", width=100, height=50, command=self.mainframe,fg_color="#0E0E0E",hover_color="#5A5A5A",corner_radius=0)
        self.menu_button_inventory.pack(pady=10)

        # 'SETTINGS' button
        self.menu_button_settings = azi.CTkButton(menu_frame, text="SETTINGS", width=100, height=50, command=self.settings, fg_color="#0E0E0E", hover_color="#5A5A5A",corner_radius=0)
        self.menu_button_settings.pack(pady=10)

        self.main_frame = azi.CTkFrame(self, border_width=2, border_color="black")
        self.main_frame.place(relx=0.1, rely=0, relwidth=0.9, relheight=1)
        self.img1 = ImageTk.PhotoImage(Image.open("./assets/bg.png"))
        l1 = Label(self.main_frame, image=self.img1)
        l1.pack()
        self.tk.call("source", "forest-dark.tcl")

    #HOME FRAME
    def home(self):

        self.main_frame = azi.CTkFrame(self, border_width=2, border_color="black",corner_radius=0)
        self.main_frame.place(relx=0.1, rely=0, relwidth=0.9, relheight=1)
        self.img1 = ImageTk.PhotoImage(Image.open("./assets/bg.png"))
        l1 = Label(self.main_frame, image=self.img1)
        l1.pack()
        #BUTTON CONFIG
        self.menu_button_home.configure(fg_color="#303030")
        self.menu_button_inventory.configure(fg_color="#0E0E0E")
        self.menu_button_menu.configure(fg_color="#0E0E0E")
        self.menu_button_settings.configure(fg_color="#0E0E0E")

    #MENU FRAME
    def menu(self):
        frame = azi.CTkFrame(self.main_frame, bg_color="black",height=800,width=1280,fg_color="#131313",corner_radius=0)
        frame.place(x=0,y=0)


        #FRAMES FOR THE PRODUCTS
        self.p1frame = azi.CTkFrame(frame,corner_radius=0,width=196,height=320,fg_color="#050505")
        self.p1frame.place(x=20,y=20)

        self.p2frame = azi.CTkFrame(frame, corner_radius=0, width=196, height=320,fg_color="#050505")
        self.p2frame.place(x=250, y=20)

        self.p3frame = azi.CTkFrame(frame, corner_radius=0, width=196, height=320,fg_color="#050505")
        self.p3frame.place(x=480, y=20)

        self.p4frame = azi.CTkFrame(frame,  corner_radius=0, width=196, height=320,fg_color="#050505")
        self.p4frame.place(x=710, y=20)

        self.p5frame = azi.CTkFrame(frame,  corner_radius=0, width=196, height=320,fg_color="#050505")
        self.p5frame.place(x=930, y=20)

        #IMAGES FOR THE PRODUCTS
        self.image1 = ImageTk.PhotoImage(Image.open("./assets/kb.png"))
        img2lbl= Label(self.p1frame,image=self.image1)
        img2lbl.place(x=-2,y=-5)

        self.p1name=azi.CTkLabel(self.p1frame,font=self.font1,text="",)
        self.p1name.place(x=17,y=210)

        self.image2 = ImageTk.PhotoImage(Image.open("./assets/mouse.png"))
        img2lbl = Label(self.p2frame, image=self.image2)
        img2lbl.place(x=-2, y=-5)

        self.p2name = azi.CTkLabel(self.p2frame, font=self.font1, text="", )
        self.p2name.place(x=32, y=210)

        self.image3 = ImageTk.PhotoImage(Image.open("./assets/hs.png"))
        img2lbl = Label(self.p3frame, image=self.image3)
        img2lbl.place(x=-2, y=-5)

        self.p3name = azi.CTkLabel(self.p3frame, font=self.font1, text="", )
        self.p3name.place(x=23, y=210)

        self.image4 = ImageTk.PhotoImage(Image.open("./assets/m.png"))
        img2lbl = Label(self.p4frame, image=self.image4)
        img2lbl.place(x=-2, y=-5)

        self.p4name = azi.CTkLabel(self.p4frame, font=self.font1, text="", )
        self.p4name.place(x=28, y=210)

        self.image5 = ImageTk.PhotoImage(Image.open("./assets/gp.png"))
        img2lbl = Label(self.p5frame, image=self.image5)
        img2lbl.place(x=-2, y=-5)

        self.p5name = azi.CTkLabel(self.p5frame, font=self.font1, text="", )
        self.p5name.place(x=50, y=210)

        cust = azi.CTkLabel(frame, font=self.font1, text="Customer:")
        cust.place(x=50, y=400)

        # ENTRY FOR THE CUSTOMER NAME
        self.custtry = azi.CTkEntry(frame, font=self.font1, width=150)
        self.custtry.place(x=180, y=400)

        #CHECKOUT BUTTON
        Checkout = azi.CTkButton(frame, font=self.font1, text="Checkout", command=self.checkout)
        Checkout.place(x=950, y=400)


        #PRICE LABEL
        self.pricelbl = azi.CTkLabel(frame, font=self.font1, text="")
        self.pricelbl.place(x=780, y=440)

        #PAYMENT LABEL
        cust = azi.CTkLabel(frame, font=self.font1, text="Payment:")
        cust.place(x=660, y=400)  # Adjusted y-coordinate
        self.paytry = azi.CTkEntry(frame, font=self.font1, width=150)
        self.paytry.place(x=780, y=400)

        #CHANGE LABEL
        self.changelbl = azi.CTkLabel(frame, font=self.font1, text="")
        self.changelbl.place(x=780, y=470)

        #reset the labels BUTTON
        reset_button = azi.CTkButton(frame, font=self.font1, text="Reset", command=self.reset_labels)
        reset_button.place(x=950, y=440)

        #total LABEL
        self.total_price_label = azi.CTkLabel(frame, font=self.font1, text="")
        self.total_price_label.place(x=780, y=440)

        update_button = azi.CTkButton(frame, font=self.font1, text="Total Price",command=self.update_total_price)
        update_button.place(x=950, y=480)



        #SALES SUMMARY BUTTON

        self.sales_summary_button = azi.CTkButton(frame, font=self.font1, text="Generate Sales Summary",
                                             command=self.generate_sales_summary)
        self.sales_summary_button.place(x=50, y=660)

        #GET THE COMBOBOX DATA
        self.p1 = azi.StringVar()
        self.p2 = azi.StringVar()
        self.p3 = azi.StringVar()
        self.p4 = azi.StringVar()
        self.p5 = azi.StringVar()

        #COMBOBOX FOR EACH PRODUCT
        self.p1qt = azi.CTkComboBox(self.p1frame,font=self.font1,variable=self.p1)
        self.p1qt.set("0")
        self.p1qt.place(x=30,y=270)

        self.p2qt = azi.CTkComboBox(self.p2frame, font=self.font1, variable=self.p2)
        self.p2qt.set("0")
        self.p2qt.place(x=30, y=270)

        self.p3qt = azi.CTkComboBox(self.p3frame, font=self.font1, variable=self.p3)
        self.p3qt.set("0")
        self.p3qt.place(x=30, y=270)

        self.p4qt = azi.CTkComboBox(self.p4frame, font=self.font1, variable=self.p4)
        self.p4qt.set("0")
        self.p4qt.place(x=30, y=270)

        self.p5qt = azi.CTkComboBox(self.p5frame, font=self.font1, variable=self.p5)
        self.p5qt.set("0")
        self.p5qt.place(x=30, y=270)

        # LOGO
        logo_img = ImageTk.PhotoImage(Image.open("assets/logo.png"))

        #LOGO INI
        logo_label = azi.CTkLabel(self.main_frame, text="", image=logo_img , corner_radius=0)
        logo_label.place(x=987, y=622)

        # calling
        self.get_products()
        self.get_qt()

        # BUTTON CONFIG
        self.menu_button_home.configure(fg_color="#0E0E0E")
        self.menu_button_inventory.configure(fg_color="#0E0E0E")
        self.menu_button_menu.configure(fg_color="#303030")
        self.menu_button_settings.configure(fg_color="#0E0E0E")

    # INVENTORY FRAME
    def mainframe(self):
        self.main_frame = azi.CTkFrame(self, border_width=0, border_color="black", fg_color="#131313", corner_radius=0)
        self.main_frame.place(relx=0.1, rely=0, relwidth=0.9, relheight=1)

        # CONNECT TO SQL
        self.connection = config.get_db_connection()

        columns = ["ID", "name", "price", "in_stock"]

        style = ttk.Style(self.main_frame)
        style.theme_use("forest-dark")

        # table
        self.tree = ttk.Treeview(self.main_frame, columns=columns, show="headings", height=15)

        # columns
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150)

        self.tree.place(x=280, y=45)

        # Put items in table
        self.populate_tree()

        # logo
        logo_img = ImageTk.PhotoImage(Image.open("assets/logo.png"))

        # Display the logo in the menu frame
        logo_label = azi.CTkLabel(self.main_frame, text="", image=logo_img, corner_radius=0)
        logo_label.place(x=987, y=622)

        #ADD STOCK BUTTON
        add_stock_button = azi.CTkButton(self.main_frame, text="Add Stock", command=self.add_stock)
        add_stock_button.place(x=50, y=45)

        cursor = self.connection.cursor()
        cursor.execute("SELECT name FROM products")
        product_names = [row[0] for row in cursor.fetchall()]

        # CHANGE PRICE BUTTON
        change_price_button = azi.CTkButton(self.main_frame, text="Change Price", command=self.change_price)
        change_price_button.place(x=50, y=85)

        # column headings
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150)

        self.tree.place(x=280, y=45)

        # get data
        self.populate_tree()

        # Add button and combo box for adding stock
        add_stock_button = azi.CTkButton(self.main_frame, text="Add Stock", command=self.add_stock)
        add_stock_button.place(x=50, y=45)

        # Use product names fetched from the database as choices for the combo box
        self.product_combobox = azi.CTkComboBox(self.main_frame, values=product_names)
        self.product_combobox.place(x=50, y=125)

        # Entry for entering the quantity to be added
        self.stock_entry = azi.CTkEntry(self.main_frame)
        self.stock_entry.place(x=50, y=160)

        # BUTTON CONFIG
        self.menu_button_home.configure(fg_color="#0E0E0E")
        self.menu_button_inventory.configure(fg_color="#303030")
        self.menu_button_menu.configure(fg_color="#0E0E0E")
        self.menu_button_settings.configure(fg_color="#0E0E0E")


    def settings(self): # SETTINGS FRAME
        frame = azi.CTkFrame(self.main_frame, bg_color="black",height=800,width=1280,fg_color="#131313",corner_radius=0)
        frame.place(x=0,y=0)

        #L ABEL FOR RECORDS SETTINGS
        RECORDS = azi.CTkLabel(frame,text="RECORDS")
        RECORDS.place(x=90, y=45)

        # RECORD SETTINGS BUTTONS
        resetrec = azi.CTkButton(self.main_frame, text="RESET RECEIPTS", command=self.delete_receipts)
        resetrec.place(x=50, y=45+35)

        resetsale = azi.CTkButton(self.main_frame, text="RESET SALES", command=self.delete_sales)
        resetsale.place(x=50, y=80+35)

        resetorder = azi.CTkButton(self.main_frame, text="RESET ORDERSTXT", command=self.delete_Orders)
        resetorder.place(x=50, y=115+35)

        # LABEL FOR DATABASE SETTINGS
        DATABASE = azi.CTkLabel(frame, text="DATABASE")
        DATABASE.place(x=265, y=45)

        # RECORD SETTINGS BUTTONS
        delete = azi.CTkButton(self.main_frame, text="DELETE DATA", command=self.delete_all_data)
        delete.place(x=230, y=45+35)

        addprod = azi.CTkButton(self.main_frame, text="ADD PRODUCTS", command=database.perp)
        addprod.place(x=230, y=80+35)

        # EXTRA
        # addprod = azi.CTkButton(self.main_frame, text="ADD PRODUCTS", command=database.perp)
        # addprod.place(x=230, y=115+35)

        # LABEL FOR DATABASE SETTINGS
        ACCOUNT = azi.CTkLabel(frame, text="ACCOUNT")
        ACCOUNT.place(x=450, y=45)

        # BUTTONS FOR DATABASE SETTINGS
        logout = azi.CTkButton(self.main_frame, text="LOGOUT", command=self.logout)
        logout.place(x=230+180, y=45 + 35)

        # logo
        logo_img = ImageTk.PhotoImage(Image.open("assets/logo.png"))

        # Display the logo in the menu frame
        logo_label = azi.CTkLabel(self.main_frame, text="", image=logo_img, corner_radius=0)
        logo_label.place(x=987, y=622)

        # BUTTON CONFIG
        self.menu_button_home.configure(fg_color="#0E0E0E")
        self.menu_button_inventory.configure(fg_color="#0E0E0E")
        self.menu_button_menu.configure(fg_color="#0E0E0E")
        self.menu_button_settings.configure(fg_color="#303030")



    #SETTINGS FUNCTIONS
    def logout(self):
        confirmation = tkinter.messagebox.askyesno("Confirmation",f"Are you sure you want to logout?\nThis means exiting the program.")
        if confirmation:
            self.destroy()


    def delete_all_data(self): # DELETE ALL DATA FROM THE TABLE FUNCTION
        confirmation = tkinter.messagebox.askyesno("Confirmation",
                                           f"Are you sure you want to delete all data from the table 'Products'?")

        if confirmation:
            try:
                # Connect to the database
                connection = config.get_db_connection()

                # Create a cursor object
                cursor = connection.cursor()

                # Define the SQL query to delete all data from the table
                query = "DELETE FROM products"

                # Execute the query
                cursor.execute(query)

                # Commit the changes
                connection.commit()

                # Close the cursor and connection
                cursor.close()
                connection.close()

                # Display success message
                tkinter.messagebox.showinfo("Success", "All data has been deleted from the table!")

            except Exception as e:
                # Display error message if an exception occurs
                tkinter.messagebox.showerror("Error", f"Error occurred: {str(e)}")



    def delete_receipts(self): #DELETE FILES FROM RECEIPTS FOLDER
        folder_path = 'Records/Receipts'
        confirmation = tkinter.messagebox.askyesno("Confirmation",f"Are you sure you want to delete all Receipts?")
        if confirmation:
            try:
                try:
                    files = os.listdir(folder_path)

                    # Iterate through each file and delete it
                    for file in files:
                        file_path = os.path.join(folder_path, file)
                        if os.path.isfile(file_path):
                            os.remove(file_path)

                    # Display success message
                    tkinter.messagebox.showinfo("Success", "All receipts has been deleted!")
                except Exception as e:
                    # Display error message if an exception occurs
                    tkinter.messagebox.showerror("Error", f"Error occurred: {str(e)}")

            except Exception as e:
                # Display error message if an exception occurs
                tkinter.messagebox.showerror("Error", f"No files in Receipts Folder")


    def delete_sales(self):#DELETE FILES FROM SALES FOLDER
        folder_path = 'Records/Sales'
        confirmation = tkinter.messagebox.askyesno("Confirmation",
                                                   f"Are you sure you want to reset the Sales Summary?")
        if confirmation:
            try:
                try:
                    files = os.listdir(folder_path)

                    # Iterate through each file and delete it
                    for file in files:
                        file_path = os.path.join(folder_path, file)
                        if os.path.isfile(file_path):
                            os.remove(file_path)

                    # Display success message
                    tkinter.messagebox.showinfo("Success", "The Sale Summary.pdf file has been deleted!")
                except Exception as e:
                    # Display error message if an exception occurs
                    tkinter.messagebox.showerror("Error", f"Error occurred: {str(e)}")
            except Exception as e:
                # Display error message if an exception occurs
                tkinter.messagebox.showerror("Error", f"No files in Sales Folder")

    def delete_Orders(self): #DELETE FILES FROM ORDERS FOLDER
        folder_path = 'Records/Orders'
        confirmation = tkinter.messagebox.askyesno("Confirmation",
                                                   f"Are you sure you want to reset Orders.txt?")
        if confirmation:
            try:
                try:
                    files = os.listdir(folder_path)

                    # Iterate through each file and delete it
                    for file in files:
                        file_path = os.path.join(folder_path, file)
                        if os.path.isfile(file_path):
                            os.remove(file_path)

                    # Display success message
                    tkinter.messagebox.showinfo("Success", "The Orders.txt file has been deleted!")
                except Exception as e:
                    # Display error message if an exception occurs
                    tkinter.messagebox.showerror("Error", f"Error occurred: {str(e)}")
            except Exception as e:
                # Display error message if an exception occurs
                tkinter.messagebox.showerror("Error", f"No files in Orders Folder")


    # INVENTORY FUNCTIONS
    def change_price(self):#CHANGE PRICE OF A CERTAIN PRODUCT
        selected_product = self.product_combobox.get()
        new_price = self.stock_entry.get()

        if not new_price.isdigit() or int(new_price) <= 0:
            tkinter.messagebox.showerror("Error", "Please enter a valid price.")
            return

        cursor = self.connection.cursor()

        # update the price in the database
        cursor.execute("UPDATE products SET price = %s WHERE name = %s", (int(new_price), selected_product))

        self.connection.commit()
        self.populate_tree()

        # clear the entry fields
        self.stock_entry.delete(0, tkinter.END)

        tkinter.messagebox.showinfo("Success", f"Price updated for {selected_product}. New price: {new_price}")

    def add_stock(self): #ADD STOCK TO A CERTAIN PRODUCT
        selected_product = self.product_combobox.get()
        quantity = self.stock_entry.get()

        if not quantity.isdigit() or int(quantity) <= 0:
            tkinter.messagebox.showerror("Error", "Please enter a valid quantity.")
            return

        cursor = self.connection.cursor()

        # current stock
        cursor.execute("SELECT in_stock FROM products WHERE name = %s", (selected_product,))
        current_stock = cursor.fetchone()[0]

        # update the stock sa database
        new_stock = current_stock + int(quantity)
        cursor.execute("UPDATE products SET in_stock = %s WHERE name = %s", (new_stock, selected_product))

        self.connection.commit()
        self.populate_tree()

        # Clear the entry fields
        self.stock_entry.delete(0, tkinter.END)

        tkinter.messagebox.showinfo("Success", f"Stock added to {selected_product}. New stock: {new_stock}")

    def populate_tree(self): #GET DATA FOR THE TREEVIEW
        results = database.fetch_products()

        # Clear existing items in the treeview
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Populate the treeview with the new data
        for row in results:
            self.tree.insert("", "end", values=row)




    #MENU FUNCTIONS (ORDERING SYSTEM)
    def get_products(self): #GET THE PRODUCTS TABLE DATA
        conn = config.get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT name,price FROM products")
        results = cursor.fetchall()

        global prod1
        global prod2
        global prod3
        global prod4
        global prod5

        prod1 = results[0]
        prod2 = results[1]
        prod3 = results[2]
        prod4 = results[3]
        prod5 = results[4]


        self.p1name.configure(text="{}\nPrice: ${}".format(prod1[0], prod1[1]))
        self.p2name.configure(text="{}\nPrice: ${}".format(prod2[0], prod2[1]))
        self.p3name.configure(text="{}\nPrice: ${}".format(prod3[0], prod3[1]))
        self.p4name.configure(text="{}\nPrice: ${}".format(prod4[0], prod4[1]))
        self.p5name.configure(text="{}\nPrice: ${}".format(prod5[0], prod5[1]))


        conn.close()

    def checkout(self): #CHECKOUT FUNCTION THAT MAKES AND UPDATES THE ORDERS.TXT AND THE RECEIPTS OF THE CUSTOMERS

        global total_price #GLOBAL VARIABLE SO I CAN USE IN OTHER FUNCTIONS
        total_price = 0
        items_bought = []  # List

        #GET DATA FROM THE COMBOBOXES
        q1 = int(self.p1.get())
        q2 = int(self.p2.get())
        q3 = int(self.p3.get())
        q4 = int(self.p4.get())
        q5 = int(self.p5.get())

        # CHECK IF THERES ANY BOUGHT ITEMS
        if q1 > 0:
            items_bought.append(f"{prod1[0]}: {q1}")
        if q2 > 0:
            items_bought.append(f"{prod2[0]}: {q2}")
        if q3 > 0:
            items_bought.append(f"{prod3[0]}: {q3}")
        if q4 > 0:
            items_bought.append(f"{prod4[0]}: {q4}")
        if q5 > 0:
            items_bought.append(f"{prod5[0]}: {q5}")

        if not items_bought:
            tkinter.messagebox.showerror("Error", "No items selected for checkout.")
            return

        #GET THE ENTRY DATA
        customer_name = self.custtry.get()
        payment_input = self.paytry.get()

        if not customer_name:
            tkinter.messagebox.showerror("Error", "Enter Customer Name!")
            return
        elif not payment_input:
            tkinter.messagebox.showerror("Error", "Enter Payment Amount!")
            return

        try:
            payment = int(payment_input)

            # get the current quantities from the database
            self.get_qt()

            # check if any product is out of stock
            out_of_stock = False

            if prodq1 == 0 and q1 > 0:
                out_of_stock = True
            if prodq2 == 0 and q2 > 0:
                out_of_stock = True
            if prodq3 == 0 and q3 > 0:
                out_of_stock = True
            if prodq4 == 0 and q4 > 0:
                out_of_stock = True
            if prodq5 == 0 and q5 > 0:
                out_of_stock = True

            if out_of_stock:
                tkinter.messagebox.showerror("Error", "Out of Stock!")
            else:
                # TOTAL PRICE CALCULATION
                total_price = q1 * prod1[1] + q2 * prod2[1] + q3 * prod3[1] + q4 * prod4[1] + q5 * prod5[1]

                if payment < total_price:
                    tkinter.messagebox.showerror("Error", "Insufficient Payment!")
                else:
                    # UPDATE THE DATABASE
                    conn = config.get_db_connection()
                    cursor = conn.cursor()

                    cursor.execute("UPDATE products SET in_stock = %s WHERE id = %s", (prodq1 - q1, 1))
                    cursor.execute("UPDATE products SET in_stock = %s WHERE id = %s", (prodq2 - q2, 2))
                    cursor.execute("UPDATE products SET in_stock = %s WHERE id = %s", (prodq3 - q3, 3))
                    cursor.execute("UPDATE products SET in_stock = %s WHERE id = %s", (prodq4 - q4, 4))
                    cursor.execute("UPDATE products SET in_stock = %s WHERE id = %s", (prodq5 - q5, 5))
                    conn.commit()
                    conn.close()

                    change = payment - total_price

                    # labels
                    self.pricelbl.configure(text=f"Total: {total_price}$")
                    self.changelbl.configure(text=f"Change: {change}$")
                    self.get_qt()

                    # RESET THE ENTRY FIELDS(MGA NAKASULAT SA ENTRY)
                    self.custtry.delete(0, tkinter.END)
                    self.paytry.delete(0, tkinter.END)

                    # MAKING OF THE TXT FILE
                    with open('Records/Orders/Orders.txt', 'a') as f:
                        f.write(f"Name: {customer_name}\n")
                        f.write(f"Items Bought:\n")
                        for item, quantity in zip(items_bought, [q1, q2, q3, q4, q5]):
                            price = prod1[1] if item.startswith(prod1[0]) else \
                                prod2[1] if item.startswith(prod2[0]) else \
                                    prod3[1] if item.startswith(prod3[0]) else \
                                        prod4[1] if item.startswith(prod4[0]) else \
                                            prod5[1] if item.startswith(prod5[0]) else 0
                            f.write(f"{item} Price: {price}$\n")
                        f.write(f"Total Price: {total_price}$\n")
                        f.write(f"Payment: {payment}$\n")
                        f.write(f"Change : {change}$\n")
                        f.write(f"------------------------\n")

                        # MAKING OF THE PDF FILE
                        pdf_filename = f'Records/Receipts/{customer_name}_Receipt.pdf'
                        pdf_canvas = canvas.Canvas(pdf_filename, pagesize=letter)

                        # GAMEHAVEN header
                        pdf_canvas.setFont("Helvetica-Bold", 16)
                        pdf_canvas.drawString(200, 750, "GAMEHAVEN")
                        pdf_canvas.setFont("Helvetica", 12)

                        # RECEIPT LAYOUT
                        pdf_canvas.drawString(250, 730, "Receipt")
                        pdf_canvas.drawString(100, 710, "-" * 50)

                        y_position = 690
                        total_price = 0

                        for item, quantity in zip(items_bought, [q1, q2, q3, q4, q5]):
                            price = prod1[1] * quantity if item.startswith(prod1[0]) else \
                                prod2[1] * quantity if item.startswith(prod2[0]) else \
                                    prod3[1] * quantity if item.startswith(prod3[0]) else \
                                        prod4[1] * quantity if item.startswith(prod4[0]) else \
                                            prod5[1] * quantity if item.startswith(prod5[0]) else 0

                            pdf_canvas.drawString(100, y_position, f"{item}")
                            pdf_canvas.drawString(250, y_position, f"${price}")
                            y_position -= 20
                            total_price += price  # UPDATE TOTAL PRICE

                        # RECEIPT DETAILS
                        pdf_canvas.drawString(100, y_position, "-" * 50)
                        pdf_canvas.drawString(100, y_position - 20, "Total Price:")
                        pdf_canvas.drawString(250, y_position - 20, f"${total_price}")

                        pdf_canvas.drawString(100, y_position - 40, "Payment:")
                        pdf_canvas.drawString(250, y_position - 40, f"${payment}")

                        pdf_canvas.drawString(100, y_position - 60, "Change:")
                        pdf_canvas.drawString(250, y_position - 60, f"${change}")

                        # FOOTER OF THE RECEIPT
                        pdf_canvas.drawString(100, y_position - 80, "-" * 50)

                        pdf_canvas.save()

                    tkinter.messagebox.showinfo("Success", "Transaction completed successfully!")

        except ValueError:
            tkinter.messagebox.showerror("Error", "Invalid Payment Amount!")

    def generate_sales_summary(self): #GENERATES THE TOTAL SALES
        # Check if 'Orders.txt' file exists
        if not os.path.exists('Records/Orders/Orders.txt'):
            tkinter.messagebox.showerror("Error", "No orders yet.")
            return

        items_sold = {}

        # MAKING OF THE PDF
        pdf_filename = 'Records/Sales/SalesSummary.pdf'
        pdf_canvas = canvas.Canvas(pdf_filename, pagesize=letter)
        pdf_canvas.setFont("Helvetica", 12)

        with open('Records/Orders/Orders.txt', 'r') as orders_file:
            lines = orders_file.readlines()
            current_customer = None
            total_price_for_customer = 0  # TOTAL PRICE OF CURRENT CUSTOMER
            y_position = 760

            for line in lines:
                if line.startswith("Name:"):
                    if current_customer is not None:
                        # Store the total price for the current customer
                        items_sold[current_customer] = total_price_for_customer

                    current_customer = line.split(':')[1].strip()
                    total_price_for_customer = 0  # Reset total price for the new customer

                    # Check if there's enough space on the current page
                    if y_position - 60 < 30:
                        pdf_canvas.showPage()  # Create a new page
                        y_position = 760  # Reset the y_position for the new page

                elif line.startswith("Total Price:"):
                    # Extract the total price for the current customer
                    total_price_for_customer += float(line.split(':')[1].split('$')[0])

            # Handle the last customer in the file
            if current_customer is not None:
                items_sold[current_customer] = total_price_for_customer

        # Write the sales summary to PDF
        self.add_sales_summary_to_pdf(pdf_canvas, items_sold, y_position)

        pdf_canvas.save()
        tkinter.messagebox.showinfo("Sales Summary", f"Sales summary generated successfully!\nTotal Sales: ${total_sale:.2f}")

    def add_sales_summary_to_pdf(self, pdf_canvas, items_sold, y_position): #CREATES NEW PAGE IF CURRENT PAGE IS FULL ON THE PDF
        # GAMEHAVEN header
        pdf_canvas.setFont("Helvetica-Bold", 16)
        pdf_canvas.drawString(200, 750, "GAMEHAVEN")
        pdf_canvas.setFont("Helvetica", 12)

        # SALES LAYOUT
        pdf_canvas.drawString(240, 730, "Total sales")
        pdf_canvas.drawString(100, 710, "-" * 50)

        y_position = 690

        global total_sale
        total_sale = 0

        for customer, total_price in items_sold.items():
            # Check if there's enough space for the customer details
            if y_position - 60 < 30:
                pdf_canvas.showPage()  # Create a new page
                y_position = 760  # Reset the y_position for the new page

            pdf_canvas.drawString(100, y_position, f"Customer:")
            pdf_canvas.drawString(250, y_position, f"{customer}")
            pdf_canvas.drawString(100, y_position - 20, f"Total Price for {customer}:")
            pdf_canvas.drawString(250, y_position -20, f"${total_price}")
            pdf_canvas.drawString(100, y_position - 40,"-"*50)
            y_position -= 60
            total_sale += total_price

        # Add total sales at the end of the document
        pdf_canvas.drawString(100, y_position , "Total Sale:")
        pdf_canvas.drawString(250, y_position , f"${total_sale}")
        pdf_canvas.drawString(100, y_position - 20,"-"*50)

    def get_qt(self):#GET THE STOCK COUNT OF THE PRODUCTS
        conn = config.get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT in_stock FROM products")
        results = cursor.fetchall()

        global prodq1, prodq2, prodq3, prodq4, prodq5
        prodq1, prodq2, prodq3, prodq4, prodq5 = [result[0] for result in results]

        self.update_stock_ui(self.p1qt, prodq1, self.p1frame)
        self.update_stock_ui(self.p2qt, prodq2, self.p2frame)
        self.update_stock_ui(self.p3qt, prodq3, self.p3frame)
        self.update_stock_ui(self.p4qt, prodq4, self.p4frame)
        self.update_stock_ui(self.p5qt, prodq5, self.p5frame)

        conn.close()

    def update_stock_ui(self, combo_box, stock_quantity, frame): #OUT OF STOCK INDICATOR
        if stock_quantity == 0:
            # If stock is 0, display a label indicating that the product is out of stock
            combo_box.destroy()
            out_of_stock_label = azi.CTkLabel(frame, text="Out of Stock", font=self.font1, width=100)
            out_of_stock_label.place(x=50, y=270)
        else:
            # If stock is greater than 0, display the combo box with appropriate values
            list1 = [str(i) for i in range(stock_quantity + 1)]
            combo_box.configure(values=list1)
            combo_box.set("0")
            combo_box.place(x=30, y=270)


    def update_total_price(self, *args): #UPDATE THE TOTAL PRICE LABEL
        q1 = int(self.p1.get())
        q2 = int(self.p2.get())
        q3 = int(self.p3.get())
        q4 = int(self.p4.get())
        q5 = int(self.p5.get())

        total_price = q1 * prod1[1] + q2 * prod2[1] + q3 * prod3[1] + q4 * prod4[1] + q5 * prod5[1]

        self.total_price_label.configure(text=f"Total: ${total_price}")

    def reset_labels(self):#RESET THE LABELS
        self.pricelbl.configure(text="")
        self.changelbl.configure(text="")
        self.total_price_label.configure(text="")

    def handle_click(self): #HANDLES THE BUTTON CLICKS FOR THE FRAMES
        self.deletepage()
        self.menu()

    def deletepage(self):#DELETES THE PAGE ONCE BUTTON IS CLICKED SO IT DOESNT DUPLICATE
        for frame in self.main_frame.winfo_children():
            frame.destroy()








#init
app = Login()
app.mainloop()