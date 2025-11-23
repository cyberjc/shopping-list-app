import csv

import customtkinter  as ctk
import matplotlib.pyplot as plt

from tkinter import messagebox

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")


class   ShopApp(ctk.CTk):
    def  __init__(self):
        super().__init__()
        self.items=[]
        item_category=["Grocery", "Stationery", "Electronics", "Household", "Clothing", "Other", "All"]


        self.title('Shopping    List')
        self.geometry('900x600')

        #main   frame
        self.main_frame = ctk.CTkFrame(self)
        self.main_frame.pack(pady=20, padx=20, fill="both", expand=True)

        # Label
        self.header = ctk.CTkLabel(self.main_frame, text="SHOPPING   LIST")
        self.header.pack(pady=10)

        #tab view
        self.tab_view = ctk.CTkTabview(self.main_frame, width=850, height=560)
        self.tab_view.pack(pady=10)

        self.add_items=self.tab_view.add("ADD  ITEMS")
        self.view_items=self.tab_view.add("VIEW ITEMS")

        #entry
        self.item=ctk.CTkEntry(self.add_items,placeholder_text="ITEM  NAME")
        self.item.pack(pady=10)

        self.amount=ctk.CTkEntry(self.add_items,placeholder_text="AMOUNT")
        self.amount.pack(pady=10)

        self.price=ctk.CTkEntry(self.add_items,placeholder_text="Price")
        self.price.pack(pady=10)

        self.category=ctk.CTkComboBox(self.add_items,values=item_category)
        self.category.pack(pady=10)

        self.add_button=ctk.CTkButton(self.add_items,text="Add Item",command=self.add_item)
        self.add_button.pack(pady=20)

        #display
        self.category_filter = ctk.CTkComboBox(self.view_items, values=item_category)
        self.category_filter.pack(pady=10)

        self.display_button = ctk.CTkButton(self.view_items, text="Display Item", command=self.display_items)
        self.display_button.pack(pady=10)

        self.edit_button =ctk.CTkButton(self.view_items,text="Edit selected",command=self.edit_selected_item)
        self.edit_button.pack(pady=5)

        self.delete_button=ctk.CTkButton(self.view_items,text="Delete  Selected",command=self.delete_selected_item)
        self.delete_button.pack(pady=5)

        self.save_button=ctk.CTkButton(self.view_items,text="Save list",command=self.save_items)
        self.save_button.pack(pady=5)

        self.graph_button= ctk.CTkButton(self.view_items, text="show graph", command=self.show_graph)
        self.graph_button.pack(pady=5)


        self.list=ctk.CTkTextbox(self.view_items,width=800,height=400)
        self.list.pack(pady=10)

        self.display_button = ctk.CTkButton(self.view_items, text="Display Item", command=self.display_items)
        self.display_button.pack(pady=10)

    def add_item(self):
        name = self.item.get()
        amount = self.amount.get()
        price = self.price.get()
        categories = self.category.get()

        # --- VALIDATION GOES HERE ---
        if not name or not amount or not price:
            messagebox.showerror("Error", "All fields are required.")
            return

        try:
            amount = int(amount)
            price = float(price)
        except ValueError:
            messagebox.showerror("Error", "Amount must be an integer and price must be numeric.")
            return
        # ----------------------------

        # If validation passes:
        self.items.append((name, amount, price, categories))

        messagebox.showinfo("ITEM", "ITEM HAS BEEN ADDED")

        self.item.delete(0, "end")
        self.amount.delete(0, "end")
        self.price.delete(0, "end")

    def display_items(self):
        selected_category = self.category_filter.get()
        self.list.delete("1.0", "end")
        total = 0

        for item in self.items:
            name, amount, price, category = item

            if selected_category == "All" or category == selected_category:
                subtotal = amount * price
                total += subtotal
                self.list.insert("end",
                                 f"{name}   Amount: {amount}  Price: ${price:.2f} "
                                 f"Category: {category}  Subtotal: ${subtotal:.2f}\n"
                                 )

        self.list.insert("end", f"\nTOTAL COST: ${total:.2f}")

    def delete_selected_item(self):
        try:
            index = self.list.index("insert").split(",")[0]
            index = int(index) - 1
            if 0 <= index < len(self.items):
                del self.items[index]
                self.display_items()
        except Exception as e:
            messagebox.showerror("Error", f"Couldn't delete item :{e} ")

    def edit_selected_item(self):
        try:
            index=self.list.index("insert").split(",")[0]
            index = int(index)-1
            if 0 <=index <  len(self.items):
                name,amount,price,category=self.items[index]
                self.item.delete(0,"end")
                self.item.insert(0,name)
                self.amount.delete(0,"end")
                self.amount.insert(0,amount)
                self.price.delete(0,"end")
                self.price.insert(0,price)
                self.category.set(category)

                del self.items[index]
                self.display_items()
        except  Exception as e :
            messagebox.showerror("Error",f"Couldn't edit item : {e}")

    def save_items(self):
        try:
            with open("shopping_list.csv", "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["Name", "Amount", "Price", "Category"])
                for item in self.items:
                    writer.writerow(item)

            messagebox.showinfo("Saved", "Items saved to shopping_list.csv")

        except Exception as e:
            messagebox.showerror("Error", f"Failed to save: {e}")

    def   show_graph(self):


        names=[item[0]  for   item in self.items ]
        totals=[item[1]*item[2]  for item   in self.items]


        plt.bar(names, totals)

        plt.xlabel("item Name")
        plt.ylabel("total  cost")
        plt.title("total cost  per shopping   item")


        plt.show()



if __name__=="__main__"   :
    app=ShopApp()
    app.mainloop()