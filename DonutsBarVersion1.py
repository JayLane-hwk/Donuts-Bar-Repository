""" Version one of my complex coding assesment code for a mocktail bar for the fictonal charecter from red vs blue"""

#Import relevant modules
from tkinter import *
import json

#create blank dictonary for user order

user_order = {}
drinks_menu = {}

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
        self.root.geometry("1320x850")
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
        
        self.drink1_btn = Button(self.main_frame, image=self.drink1_image, text= "Chupathingy", compound="top", bg="white", command= lambda: self.add_to_order(1))
        self.drink1_btn.grid(column=1, row = 2)
        
      
        self.drink2_btn = Button(self.main_frame, image=self.drink2_image, text= "Private \n Biscuit", compound="top", bg="white", command =lambda:self.add_to_order(2))
        self.drink2_btn.grid(column=2, row = 2)


        self.drink3_btn = Button(self.main_frame, image=self.drink3_image, text= "Captain \n Shamrock", compound="top", bg="white", command =lambda: self.add_to_order(3))
        self.drink3_btn.grid(column=3, row = 2,)


        self.drink4_btn = Button(self.main_frame, image=self.drink4_image, text= "Velocirocker", compound="top", bg="white", command = lambda:self.add_to_order(4))
        self.drink4_btn.grid(column=4, row = 2)
        
    
        #create frame for the drinks menu to be packed into ----------
        
        #Create text for menu display widget
        self.display_menu = "1. Chupathingy | $7.50 \n Ginger, Lemon Tonic \n \n 2. Private Biscuit | $6.00 \n Raspberry, Cherry, Lightish Red (Pink) Lemonade \n \n 3.Captain Shamrock | $9.00 \n Blue Hawaiian Mocktail \n \n 4.Velocirockter | $5.50 \n  Mint, Mango, Green tea, on the rocks"        
        
        self.menu_frame = Frame(self.main_frame)
        self.menu_frame.grid(column=3,row=1, columnspan=2, padx=50)

        self.menu_label = Label(self.menu_frame, text=self.display_menu, justify="left", image = self.menu_image, compound="center", fg="white", font="Veranda 13")
        self.menu_label.grid(column=0, row = 1)
        
        
        #OPTIONS BAR ---------------------------------- ----------------------------- 
        #create a side bar to display the order itself, and the buttons in it

        #make the side bar
        self.options_frame = Frame(root, bg="#333333")
        self.options_frame.grid(column=5, row = 1, sticky ="nsew", ipadx=40, ipady =35) #strerches fro, top to bottom

        #Make the order display box and title
        self.options_title = Label(self.options_frame, text="Order:",bg="#333333", fg = "white", font= "Veranda 14")
        self.options_title.pack()
        
        #ORDER FRAME ---------------------------------------------
        
        self.order_box = Frame(self.options_frame, bg="white")
        self.order_box.pack(pady = 10, padx = 10, ipady = 150, fill = "x")
        
        #turn off pack propogation so frame doesn't expand when text is entered
        self.order_box.pack_propagate(0)
        
        self.order_display = Label(self.order_box, text = "", bg = "white", font = "Veranda 13", justify = "left")
        self.order_display.pack()
        
        
        #---------------------------------------------------------------------------------------
        
        #Total display
        self.total_display = Label(self.options_frame, text = f"Total: 0", bg="#333333", fg = "white", font="Veranda 13")
        self.total_display.pack()        

        #Make the buttons for the user in the option frame
        
        #print recipt button
        self.print_button = Button(self.options_frame, text = "Confirm Order/Print Receipt")
        self.print_button.pack()

        #Cancel order button
        self.cancel_button = Button(self.options_frame, text = "Cancel Order")
        self.cancel_button.pack()
        
        #Exit program button
        self.exit_button = Button(self.options_frame, text = "Quit Menu")
        self.exit_button.pack()      
        
        #Name for order entry box
        self.name_entry_label = Label(self.options_frame, text="Enter a Name for the order")
        self.name_entry_label.pack()
        
        self.name_entry = Entry(self.options_frame)
        self.name_entry.pack()        
        
        
        #BUTTON FUNCTIONS ================================================================================
    
    def add_to_order(self,number):
        #Make function for adding a drink to an order
    
        self.number = number
        
        #First check if the drink is already in the order, if so, update the amount to reflect that.
        if f"Drink {self.number}" in user_order:
            user_order[f"Drink {self.number}"]["Amount"] += 1
        
        else:
            user_order.update({f"Drink {self.number}": 
                   {"Name":drinks_menu[f"Drink {self.number}"]["Name"],
                    "Price":drinks_menu[f"Drink {self.number}"]["Price"], 
                    "Amount":drinks_menu[f"Drink {self.number}"]["Amount"]} })        
    
        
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
            order = f'\n{user_order[drink]["Amount"]}x. {user_order[drink]["Name"]} | ${user_order[drink]["Amount"] * user_order[drink]["Price"]}'
            string = string + order
        
            self.order_display.configure(text = string)
    
    def print_order():
        pass
    
    def cancel_order():
        pass
    
    def exit_program():
        pass
    

        
#Main program ------------

root = Tk()

MyApp = Bar_GUI(root)
root.mainloop()
