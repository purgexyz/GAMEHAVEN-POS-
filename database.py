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
from CTkTable import *
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
import config


def create_table():
    conn = config.get_db_connection()
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Products (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(255),
            price INT,
            in_stock INT)''' )
    conn.commit()
    conn.close()

def fetch_products():
    conn = config.get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM PRODUCTS")
    products = cursor.fetchall()
    conn.close()
    return products

def insert_product(name, price, in_stock):
    conn = config.get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO Products (name, price, in_stock) VALUES (%s, %s, %s)",
                   (name, price, in_stock))
    conn.commit()
    conn.close()

def delete_product(product_id):
    conn = config.get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Products WHERE id = %s",
                   (product_id,))
    conn.commit()
    conn.close()

def update_product(new_name, new_stock, new_price, product_id):
    conn = config.get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE Products SET name = %s, in_stock = %s, price = %s WHERE id = %s",
                   (new_name, new_stock, new_price, product_id))
    conn.commit()
    conn.close()

def id_exists(product_id):
    conn = config.get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM Products WHERE id = %s",
                   (product_id,))
    result = cursor.fetchone()
    conn.close()
    return result[0] > 0

def perp():
    confirmation = tkinter.messagebox.askyesno("Confirmation",
                                               f"Are you sure you want to add data to the table 'Products'?\nThis gives you the default data with 5 stocks each item")

    if confirmation:
        try:
            perph = [
                (1,"Gaming Keyboard", 60, 5),
                (2,"Gaming Mouse", 50, 5),
                (3,"Gaming Headset", 70, 5),
                (4,"Gaming Monitor", 120, 5),
                (5,"Game Pack", 40, 5)
            ]

            conn = pymysql.connect(
                host='localhost',
                user='root',
                password='',
                database='Products',
            )
            cursor = conn.cursor()

            for i in perph:
                cursor.execute("INSERT INTO Products (id,name, price, in_stock) VALUES (%s,%s, %s, %s)", i)
            tkinter.messagebox.showinfo("Success", "All data has been added to the table!")
            conn.commit()
            conn.close()

        except Exception as e:
            # Display error message if an exception occurs
            tkinter.messagebox.showerror("Error", f"You already added the products")





def delete_table():
    conn = config.get_db_connection()
    cursor = conn.cursor()

    cursor.execute("DROP TABLE IF EXISTS Products")

    conn.commit()
    conn.close()


#delete_table()
#create_table()
#perp()
