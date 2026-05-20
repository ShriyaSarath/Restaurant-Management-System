import tkinter as tk
from tkinter import ttk, messagebox

class RestaurantApp:
    def __init__(self,root):
        self.root = root
        self.root.title("Restaurant App")
        self.root.geometry("600x500")

        self.menu = {
            "Fries Meal": 2,
            'Lunch Meal': 2,
            "Burger Meal": 3,
            "Pizza Meal": 4,
            "Cheese Burger": 2.5,
            "Drinks": 1
     }
        
        try:
            self.bg = tk.PhotoImage(file="food.png")

            canvas = tk.Canvas(root,width=600, height=500)
            canvas.pack(fill="both", expand=True)

            canvas.create_image(0,0, image=self.bg, anchor="nw")

            self.frame = ttk.Frame(root, padding=20)
            canvas.create_window(300, 250, window=self.frame)

        except:
            self.frame = ttk.Frame(root, padding=20)
            self.frame.pack(pady=20)


        ttk.Label(
            self.frame,
            text="Restaurant Order Management",
            font=("Arial", 18, "bold")
        ).grid(row=0, columnspan=2, pady=10)

        self.qty = {}

        for i, (item, price) in enumerate(self.menu.items(),start=1):
            ttk.Label(
                self.frame,
                text=f"{item} (${price})"
            ).grid(row=i, column=0, padx=10, pady = 5)

            var = tk.IntVar()

            tk.Spinbox(
                self.frame,
                from_=0,
                to=20,
                width=5,
                textvariable=var
            ).grid(row=i, column=1)

            self.qty[item] = var

        ttk.Button(
            self.frame,
            text="Place Order",
            command=self.place_order
        ).grid(row=8, column=0, pady=15)

        ttk.Button(
            self.frame,
            text="Clear",
            command=self.clear
        ).grid(row=8, column=1)

    def place_order(self):
        total = 0
        bill = "ORDER SUMMARY\n\n"

        for item, var in self.qty.items():
            q = var.get()
            if q >0:
                cost = q * self.menu[item]
                total += cost
                bill +=f"{item} x {q} = ${total}"
                messagebox.showerror(
                    "Error",
                    "Please order something"
                )
            
            else:
                bill += f"\nTotal = ${total}"
                messagebox.showinfo(
                    "Bill",
                    bill
                )

    def clear(self):

        for var in self.qty.values():
          var.set(0)

root = tk.Tk()
app = RestaurantApp(root)
root.mainloop()

