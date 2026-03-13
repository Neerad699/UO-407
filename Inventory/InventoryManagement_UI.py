import csv
import os
import tkinter as tk
from tkinter import ttk, messagebox

FILENAME = "inventory.csv"

# ===============================
# File Initialization
# ===============================
def initialize_inventory():
    if not os.path.exists(FILENAME):
        with open(FILENAME, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["ID","Name","Quantity","Price"])


# ===============================
# Load Data Into Table
# ===============================
def load_data():
    tree.delete(*tree.get_children())

    if not os.path.exists(FILENAME):
        return

    with open(FILENAME,'r') as file:
        reader = csv.DictReader(file)

        for row in reader:
            tree.insert("",tk.END,
                        values=(row["ID"],
                                row["Name"],
                                row["Quantity"],
                                row["Price"]))


# ===============================
# Add Item
# ===============================
def add_item():

    item_id = id_entry.get()
    name = name_entry.get()
    qty = qty_entry.get()
    price = price_entry.get()

    if not item_id or not name or not qty or not price:
        messagebox.showerror("Error","All fields required")
        return

    with open(FILENAME,'a',newline='') as file:
        writer = csv.writer(file)
        writer.writerow([item_id,name,qty,price])

    clear_fields()
    load_data()

    messagebox.showinfo("Success","Item Added Successfully")


# ===============================
# Update Item
# ===============================
def update_item():

    selected = tree.selection()

    if not selected:
        messagebox.showerror("Error","Select an item first")
        return

    item = tree.item(selected)
    item_id = item["values"][0]

    rows = []

    with open(FILENAME,'r') as file:
        reader = csv.DictReader(file)

        for row in reader:

            if row["ID"] == str(item_id):
                row["Name"] = name_entry.get()
                row["Quantity"] = qty_entry.get()
                row["Price"] = price_entry.get()

            rows.append(row)

    with open(FILENAME,'w',newline='') as file:
        writer = csv.DictWriter(file,
                                fieldnames=["ID","Name","Quantity","Price"])
        writer.writeheader()
        writer.writerows(rows)

    load_data()
    clear_fields()

    messagebox.showinfo("Updated","Item Updated Successfully")


# ===============================
# Delete Item
# ===============================
def delete_item():

    selected = tree.selection()

    if not selected:
        messagebox.showerror("Error","Select an item first")
        return

    item = tree.item(selected)
    item_id = item["values"][0]

    rows = []

    with open(FILENAME,'r') as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["ID"] != str(item_id):
                rows.append(row)

    with open(FILENAME,'w',newline='') as file:
        writer = csv.DictWriter(file,
                                fieldnames=["ID","Name","Quantity","Price"])
        writer.writeheader()
        writer.writerows(rows)

    load_data()

    messagebox.showinfo("Deleted","Item Deleted Successfully")


# ===============================
# Search Item
# ===============================
def search_item():

    keyword = search_entry.get().lower()

    tree.delete(*tree.get_children())

    with open(FILENAME,'r') as file:
        reader = csv.DictReader(file)

        for row in reader:
            if keyword in row["Name"].lower():
                tree.insert("",tk.END,
                            values=(row["ID"],
                                    row["Name"],
                                    row["Quantity"],
                                    row["Price"]))


# ===============================
# Clear Input Fields
# ===============================
def clear_fields():

    id_entry.delete(0,tk.END)
    name_entry.delete(0,tk.END)
    qty_entry.delete(0,tk.END)
    price_entry.delete(0,tk.END)


# ===============================
# Fill Fields When Row Selected
# ===============================
def select_item(event):

    selected = tree.selection()

    if selected:

        item = tree.item(selected)
        values = item["values"]

        clear_fields()

        id_entry.insert(0,values[0])
        name_entry.insert(0,values[1])
        qty_entry.insert(0,values[2])
        price_entry.insert(0,values[3])


# ===============================
# Main Window
# ===============================
root = tk.Tk()
root.title("Inventory Management System")
root.geometry("900x550")

initialize_inventory()

# ===============================
# Title
# ===============================
title = tk.Label(root,
                 text="Inventory Management System",
                 font=("Arial",20,"bold"))
title.pack(pady=10)


# ===============================
# Input Frame
# ===============================
input_frame = tk.Frame(root)
input_frame.pack(pady=10)

tk.Label(input_frame,text="Item ID").grid(row=0,column=0,padx=10)
id_entry = tk.Entry(input_frame)
id_entry.grid(row=0,column=1)

tk.Label(input_frame,text="Name").grid(row=0,column=2,padx=10)
name_entry = tk.Entry(input_frame)
name_entry.grid(row=0,column=3)

tk.Label(input_frame,text="Quantity").grid(row=1,column=0,padx=10)
qty_entry = tk.Entry(input_frame)
qty_entry.grid(row=1,column=1)

tk.Label(input_frame,text="Price").grid(row=1,column=2,padx=10)
price_entry = tk.Entry(input_frame)
price_entry.grid(row=1,column=3)


# ===============================
# Buttons
# ===============================
btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

tk.Button(btn_frame,
          text="Add Item",
          width=15,
          command=add_item).grid(row=0,column=0,padx=5)

tk.Button(btn_frame,
          text="Update Item",
          width=15,
          command=update_item).grid(row=0,column=1,padx=5)

tk.Button(btn_frame,
          text="Delete Item",
          width=15,
          command=delete_item).grid(row=0,column=2,padx=5)

tk.Button(btn_frame,
          text="Clear",
          width=15,
          command=clear_fields).grid(row=0,column=3,padx=5)


# ===============================
# Search Bar
# ===============================
search_frame = tk.Frame(root)
search_frame.pack(pady=10)

tk.Label(search_frame,text="Search Item").grid(row=0,column=0,padx=5)

search_entry = tk.Entry(search_frame)
search_entry.grid(row=0,column=1,padx=5)

tk.Button(search_frame,
          text="Search",
          command=search_item).grid(row=0,column=2,padx=5)

tk.Button(search_frame,
          text="Show All",
          command=load_data).grid(row=0,column=3,padx=5)


# ===============================
# Table
# ===============================
tree = ttk.Treeview(root,
                    columns=("ID","Name","Quantity","Price"),
                    show="headings")

tree.heading("ID",text="ID")
tree.heading("Name",text="Name")
tree.heading("Quantity",text="Quantity")
tree.heading("Price",text="Price")

tree.column("ID",width=80)
tree.column("Name",width=200)
tree.column("Quantity",width=120)
tree.column("Price",width=120)

tree.pack(fill="both",expand=True,pady=10)

tree.bind("<ButtonRelease-1>",select_item)


# ===============================
# Start
# ===============================
load_data()

root.mainloop()