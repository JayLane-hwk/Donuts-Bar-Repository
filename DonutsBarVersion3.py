""" Version one of my complex coding assesment code for a mocktail bar for the fictonal charecter from red vs blue"""

#Import relevant modules
from tkinter import *
from tkinter import ttk
from tkinter import messagebox 
import json

#create blank dictonary for user order

click_count = 0 

user_order = {}
drinks_menu = {}
drink_max = 10
#spinbox_list = []

#Drinks menu option 2 -----------

#create quiz using json files 
with open("DrinksMenu.json") as f:
    data = json.load(f)

for key,value in data.items():
    drinks_menu.update({key:value})


#create class for gui
class Bar_GUI:
    #make class containing all GUI elements 

    def __init__(self, root):
        
        #Define root/ window and that windows title
        self.root = root
        self.root.title("Donut's (Mocktail) Bar")
        self.root.geometry("1380x850")
        self.root.resizable(0,0)
        self.root.configure(bg="black")     
        
        #MAIN WINDOW ---------------------------------------------------------------------
        #create the main window of the program, and row/columts dimensions/details 
        #self.root.rowconfigure(0, weight = 1) #allow the row to grow vertically
        #self.root.columnconfigure(1,weight = 1) #content column: exampnds to fill remaining space\\

        
        #Define images to be used in GUI ---------

        self.drink1_image = PhotoImage(file="drink1.png")
        self.drink1_image = self.drink1_image.subsample(9)
        
        self.drink2_image = PhotoImage(file="drink2.png")
        self.drink2_image = self.drink2_image.subsample(9)
        
        self.drink3_image = PhotoImage(file="drink3.png")
        self.drink3_image = self.drink3_image.subsample(9)
        
        self.drink4_image = PhotoImage(file="drink4.png")
        self.drink4_image = self.drink4_image.subsample(9)
        
        self.menu_image = PhotoImage(file="menu_bg.png")
        self.menu_image = self.menu_image.subsample(5)
        
        self.main_image = PhotoImage(file="main_bg.png")
        self.main_image = self.main_image.subsample(2)
        
        self.title_image = PhotoImage(file="bar_sign.png")
        self.title_image = self.title_image.subsample(6)
        
        self.help_image = PhotoImage(file="help_bubble.png")
        self.help_image = self.help_image.subsample(2)
        
        
        #SIGN FRAME ================================
        
        self.sign_frame = Frame(root, bg = "black")
        self.sign_frame.grid(column = 0, row = 0, columnspan = 4)
        
        self.bar_sign = Label(self.sign_frame, image = self.title_image, bg="black", justify = "left")
        self.bar_sign.grid(column=0,row=0,)                
        
        
        #Create main frame to align buttons into
        
        self.main_frame = Frame(root, bg="black")
        self.main_frame.grid(column=0,row=1, columnspan = 5)
        
        self.main_background = Label(self.main_frame, image=self.main_image, bg="black")
        self.main_background.grid(column=0,row=1,columnspan=5, rowspan=3)
        
        #MAKE COLUMNS 1 - 4 thinner so all the drinks fit together nicley, and the menu can fit on column 5 nicely
        
        #main_frame.columnconfigure(1, minsize=50)
        #main_frame.columnconfigure(2, minsize=50)
        #main_frame.columnconfigure(3, minsize=50)
        #main_frame.columnconfigure(4, minsize=50)
        
        #Create drink buttons using images established ---------
        
        #define drink varibles for use in command later
        
        self.drink1_btn = Button(self.main_frame, image=self.drink1_image, text= "Chupathingy", compound="top", bg="white", command= lambda: self.add_to_order("Drink 1"))
        self.drink1_btn.grid(column=1, row = 2)
        
      
        self.drink2_btn = Button(self.main_frame, image=self.drink2_image, text= "Private \n Biscuit", compound="top", bg="white", command =lambda:self.add_to_order("Drink 2"))
        self.drink2_btn.grid(column=2, row = 2)


        self.drink3_btn = Button(self.main_frame, image=self.drink3_image, text= "Captain \n Shamrock", compound="top", bg="white", command =lambda: self.add_to_order("Drink 3"))
        self.drink3_btn.grid(column=3, row = 2,)


        self.drink4_btn = Button(self.main_frame, image=self.drink4_image, text= "Velocirocker", compound="top", bg="white", command = lambda:self.add_to_order("Drink 4"))
        self.drink4_btn.grid(column=4, row = 2)
        
    
        #create frame for the drinks menu to be packed into ----------
        
        #Create text for menu display widget
        self.display_menu = "1. Chupathingy | $7.50 \n Ginger, Lemon Tonic \n \n 2. Private Biscuit | $6.00 \n Raspberry, Cherry, Lightish Red (Pink) Lemonade \n \n 3.Captain Shamrock | $9.00 \n Blue Hawaiian Mocktail \n \n 4.Velocirockter | $5.50 \n  Mint, Mango, Green tea, on the rocks"        
        
        self.menu_frame = Frame(self.main_frame)
        self.menu_frame.grid(column=3,row=1, columnspan=2, padx=50)

        self.menu_label = Label(self.menu_frame, text=self.display_menu, justify="left", image = self.menu_image, compound="center", fg="white", font="Veranda 13", bg = "black")
        self.menu_label.grid(column=0, row = 1)
        
        
        #OPTIONS BAR ---------------------------------- ----------------------------- 
        #create a side bar to display the order itself, and the buttons in it
        
        #make the side bar
        self.options_frame = Frame(root, bg="#333333")
        self.options_frame.grid(column=5, row = 1, sticky ="nsew", ipadx=30, ipady =35) #strerches fro, top to bottom

        #Make the order display box and title
        self.options_title = Label(self.options_frame, text="Order:",bg="#333333", fg = "white", font= "Veranda 14")
        self.options_title.pack()
        
        #ORDER FRAME ---------------------------------------------
        
        self.order_box = Frame(self.options_frame, bg="white")
        self.order_box.pack(pady = 10, padx = 10, ipady = 70, fill = "x")
        
        #turn off pack propogation so frame doesn't expand when text is entered
        self.order_box.pack_propagate(0)
        
        self.order_display = Label(self.order_box, text = "", bg = "white", font = "Veranda 13", justify = "left")
        self.order_display.pack()
        
        
        #---------------------------------------------------------------------------------------
        
        #Total display
        self.total_display = Label(self.options_frame, text = f"Total: $0.00", bg="#333333", fg = "white", font="Veranda 13")
        self.total_display.pack()        
        
        
        #Name for order entry box
        self.name_entry_label = Label(self.options_frame, text="Enter a Name for the order", font="Veranda 10",)
        self.name_entry_label.pack(ipadx = 20, ipady =15, side = TOP)
        
        self.name_entry = Entry(self.options_frame)
        self.name_entry.pack(ipadx = 35, ipady =15, side = TOP) 
        

        #Make the buttons for the user in the option frame
        
        #print recipt button
        self.print_button = Button(self.options_frame, text = "Confirm Order/Print Receipt", font="Veranda 10", command = lambda: self.print_order())
        self.print_button.pack(ipadx = 40, ipady =15, side = TOP, pady = 10, )

        #Cancel order button
        self.cancel_button = Button(self.options_frame, text = "Cancel Order", font="Veranda 10", command = lambda: self.cancel_order())
        self.cancel_button.pack(ipadx = 40, ipady =15, side = TOP, pady = 10,)
        
        #Exit program button
        self.exit_button = Button(self.options_frame, text = "Quit Menu", command=root.destroy)
        self.exit_button.pack()      
        
     
        
        #Version 2 buttons =============
        
        self.info_button = Button(self.options_frame, text = "Help", command = lambda: self.display_help())
        self.info_button.pack()
        
        self.edit_button = Button(self.options_frame, text = "Edit Order", command = lambda: self.edit_order())
        self.edit_button.pack()
        
        
        #BUTTON FUNCTIONS ================================================================================
    
    def add_to_order(self,drink_num):
        #Make function for adding a drink to an order
    
        self.drink = drink_num
        
        #First check if the drink is already in the order
        if f"{self.drink}" in user_order:
            
            #if there are less than 10 of this drink, update the amount
            if user_order[f"{self.drink}"]["Amount"] < drink_max:
                user_order[f"{self.drink}"]["Amount"] += 1
                
            #if there are more than 10 drinks, present the information, and reset the amount at 10
            else:
                messagebox.showinfo("showinfo",f"Due to Company Policy, you may not order more than {drink_max} of an individual drink per order")
                #user_order[f"Drink {self.number}"]["Amount"] == 10                
                
        
        else:
            user_order.update({f"{self.drink}": 
                   {"Name":drinks_menu[f"{self.drink}"]["Name"],
                    "Price":drinks_menu[f"{self.drink}"]["Price"], 
                    "Amount":drinks_menu[f"{self.drink}"]["Amount"]} })        
    
        
        #Call total function to Update total display when a drink is added-----
        self.total_display.configure(text = self.caclulate_total())
        self.order_display.configure(text = self.display_order())
        
        #Call order display function to update the order text when a drink is added
    
    def caclulate_total(self):
        #Function to calculate the orders current total, and configure the total display text to match
        total = 0
        for drink in user_order:
            number = user_order[drink]["Amount"] * user_order[drink]["Price"]
            total += number
            
            self.total_display.configure(text = f"Total: ${total:.2f}")
            
    def display_order(self):
        string = " "
        for drink in user_order:
            order = f'\n{user_order[drink]["Amount"]}x. {user_order[drink]["Name"]} | ${user_order[drink]["Amount"] * user_order[drink]["Price"]:.2f}'
            string = string + order
        
            self.order_display.configure(text = string)
    
    
    def print_order(self):
        """function to print the order to a text file"""
        
        #get name for order from entry box
        name = self.name_entry.get()
        
        #Validate the entry isn't blank
        if name == "":
            #present user with the error if it is blank
            messagebox.showerror("showerror","Please input a name for your order")
        else:
        
        #once not blank, Validate the entry is a string of letters, contianing no numbers or other charectters
            if name.isalpha() == True:
                
                #once all leters, check that the order isn't blank
                if user_order == {}:
                    messagebox.showerror("showerror","Please order at least one item")
                    
                else:
            #if entry and order pass ALL validation, write the recipt to text file, and wipe the order so a new one can be started
                    with open("receipt.txt", "w") as f:
                        f.write(f'Name: {name}, Order: {user_order},')
                    
                    #clear order and entry box
                    user_order.clear()
                    self.order_display.configure(text = "")
                    self.total_display.configure(text = "Total: $0.00")
                    self.name_entry.delete(0, 'end')
                    messagebox.showinfo("showinfo",f"Order Confirmed! Please wait for your order name to be called. ")
                    
            #produce error for if entry conaitns numbers or charecetrs. 
            else: 
                messagebox.showerror("showerror","Order Names cannot contain numbers or special characters")
                self.name_entry.delete(0,'end')
            
    
    def cancel_order(self):
        
        result = messagebox.askyesno("askyesno", "Are you sure you want to cancel this order?")
        
        if result == True:
            user_order.clear()
            self.order_display.configure(text = "")
            self.total_display.configure(text = "Total: $0.00")
            
            messagebox.showinfo("showinfo",f"Order Canceled. ")
        else: 
            print()
       
       
       #VERSION 2 BUTTONS ==================================================================\
    
    def display_help(self):
        
        info_text = f"""Hello & Welcome to Donuts (Mocktail) Bar! \n 
        - To add a drink to order, simply press on the button with that drink's label + image \n 
        - To delete, or restart your order, click the 'Cancel Order' button. \n 
        - To confirm your order, enter a name under the 'Enter Order Name' label, 
          then press the 'Confirm Order/Print Receipt' button 
          (This will also clear your order for a new entry)  \n
        - To exit the program, click the 'Quit Menu' Button \n 
        - To Edit your order, click the edit your order button, then 
          adjust amounts of each drink in your order 
          (to remove drinks simply set the amount to 0). \n
        - To close this window, press 'Okay'.
        """
        
        #Make frame 
        
        self.help_box = Frame(self.root, bg = "#FCA2D8")
        self.help_box.grid(row = 1, column = 1, columnspan=4) 
        
        
        self.help_bubble = Label(self.help_box, text = info_text, anchor = 'nw', justify = 'left', image = self.help_image ,compound = "center", fg = "black", font = "Veranda 12 bold", bg = "#FCA2D8")
        self.help_bubble.grid(column =0, row=0,)
    
        
        self.done_button = Button(self.help_box, text = "Okay", fg = "black", font = "Veranda 13", command = lambda: self.main_frame.tkraise())
        self.done_button.grid(column = 0, row =2, ipady = 10, ipadx = 10, pady = 5)
                        
    
    def edit_order(self):
        
        self.edit_frame = Frame(self.root, bg = "white", highlightbackground="#FCA2D8", highlightthickness= 5)
        self.edit_frame.grid(row = 1, column = 1, columnspan=4) 
        
        self.edit_label = Label(self.edit_frame, text = "Edit your order", anchor = 'n', fg = "black", font = "Veranda 12 bold", bg = "#FCA2D8")
        self.edit_label.grid(column =0, row=0, columnspan = 5, ipadx=70)

        self.options = []
        for drink in user_order:
            self.options.append(user_order[drink]["Name"])
        
        
        #Create label for every drink in list
        self.drink_entry = ttk.Combobox(self.edit_frame, state="readonly", font = "Veranda 12", values = self.options)
        self.drink_entry.grid(column = 0, row = 1, pady = 5, padx = 10)
        
        self.amount_box = Spinbox(self.edit_frame, from_ = 1, to = 10, width = 10)
        self.amount_box.grid(column = 1, row = 1, pady = 5, padx = 10)    
        
        self.delete_button = Button(self.edit_frame, text = "Remove", command = lambda: self.remove_drink())
        self.delete_button.grid(column =2, row = 1, pady = 5, padx = 10)

        self.confirm_button = Button(self.edit_frame, text = "Confirm", fg = "black", font = "Veranda 13", command = lambda: [self.main_frame.tkraise(), self.update_amounts()])
        self.confirm_button.grid(column = 0, row =2, ipady = 10, ipadx = 10, pady = 5) 
        
        self.exit_button = Button(self.edit_frame, text = "Cancel", fg = "black", font = "Veranda 13", command = lambda: self.main_frame.tkraise())
        self.exit_button.grid(column = 1, row =2, ipady = 10, ipadx = 10, pady = 5)         
        
    
    def update_amounts(self):
        
        
        if self.drink_entry.get() == "Chupathingy":
            user_order["Drink 1"]["Amount"] = int(self.amount_box.get())

            
        elif self.drink_entry.get() == "Private Biscuit":
            user_order["Drink 2"]["Amount"] = int(self.amount_box.get())

            
        elif self.drink_entry.get() == "Captain Shamrock":
            user_order["Drink 3"]["Amount"] = int(self.amount_box.get())
            
            
        else:
            user_order["Drink 4"]["Amount"] = int(self.amount_box.get())
            
        
        self.total_display.configure(text = self.caclulate_total())
        self.order_display.configure(text = self.display_order())   
        
    def remove_drink(self):
        
        if self.drink_entry.get() == "Chupathingy":
            user_order.pop("Drink 1")
            
        elif self.drink_entry.get() == "Private Biscuit":
            user_order.pop("Drink 2")
       
        elif self.drink_entry.get() == "Captain Shamrock":
            user_order.pop("Drink 3")
           
        else:
            user_order.pop("Drink 4")
            
       
        self.total_display.configure(text = self.caclulate_total())
        self.order_display.configure(text = self.display_order())          
        
        
#Main program ------------

root = Tk()

MyApp = Bar_GUI(root)
root.mainloop()
