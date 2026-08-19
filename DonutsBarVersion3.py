""" Version three of my complex coding assesment code for a mocktail bar for the fictonal charecter from red vs blue"""

#Import relevant modules
from tkinter import *
from tkinter import ttk
from tkinter import messagebox 
import json

#Define relevant global varibles that will be used throughout the program

user_order = {}
drinks_menu = {}
drink_max = 10

#Using a Json file, import the drinks menu into the dictonary created above
with open("DrinksMenu.json") as f:
    data = json.load(f)

for key,value in data.items():
    drinks_menu.update({key:value})


#Create a class for all GUI 
class Bar_GUI:
    """make class containing all GUI elements """

    def __init__(self, root):
        
        #ROOT------------------------------------------------------ ROOT
        """create the main root, and relevant details """
        self.root = root
        self.root.title("Donut's (Mocktail) Bar")
        self.root.geometry("1345x850")
        self.root.resizable(0,0)
        self.root.configure(bg="black")     
        
        #IMAGES ---------------------------------------------------------IMAGES
        """define background and button images to be used in the program """
        
        #Drink images:
        self.drink1_image = PhotoImage(file="drink1.png")
        self.drink1_image = self.drink1_image.subsample(9)
        
        self.drink2_image = PhotoImage(file="drink2.png")
        self.drink2_image = self.drink2_image.subsample(9)
        
        self.drink3_image = PhotoImage(file="drink3.png")
        self.drink3_image = self.drink3_image.subsample(9)
        
        self.drink4_image = PhotoImage(file="drink4.png")
        self.drink4_image = self.drink4_image.subsample(9)
        
        
        #Backgrounds:
        self.menu_image = PhotoImage(file="menu_bg.png")
        self.menu_image = self.menu_image.subsample(5)
        
        self.main_image = PhotoImage(file="main_bg.png")
        self.main_image = self.main_image.subsample(2)
        
        self.title_image = PhotoImage(file="bar_sign.png")
        self.title_image = self.title_image.subsample(6)
        
        self.help_image = PhotoImage(file="help_bubble.png")
        self.help_image = self.help_image.subsample(2)
        
        
        #BAR TITLE ------------------------------------------------------ BAR TITLE
        
        """Create frame for the bars sign/title"""
        self.sign_frame = Frame(root, bg = "black")
        self.sign_frame.grid(column = 0, row = 0, columnspan = 4)
        
        self.bar_sign = Label(self.sign_frame, image = self.title_image, bg="black", justify = "left")
        self.bar_sign.grid(column=0,row=0,)                
        
        
        #MAIN FRAME --------------------------------------------------------------------------------- MAIN FRAME 
        
        """create main frame to align buttons intoframe"""
        self.main_frame = Frame(root, bg="black")
        self.main_frame.grid(column=0,row=1, columnspan = 5)
        
        #give the frame a background image
        self.main_background = Label(self.main_frame, image=self.main_image, bg="black")
        self.main_background.grid(column=0,row=1,columnspan=5, rowspan=3)
        
        #DRINK BUTTONS --------------------------------------------------------------------------------------------------------------------------- DRINK BUTTONS
        
        """create a button for all drink options in menu, using thier images, and the add drink command"""
        
        self.drink1_btn = Button(self.main_frame, image=self.drink1_image, text= "Chupathingy", compound="top", bg="white", command= lambda: self.add_to_order("Drink 1"))
        self.drink1_btn.grid(column=1, row = 2)
        
      
        self.drink2_btn = Button(self.main_frame, image=self.drink2_image, text= "Private \n Biscuit", compound="top", bg="white", command =lambda:self.add_to_order("Drink 2"))
        self.drink2_btn.grid(column=2, row = 2)


        self.drink3_btn = Button(self.main_frame, image=self.drink3_image, text= "Captain \n Shamrock", compound="top", bg="white", command =lambda: self.add_to_order("Drink 3"))
        self.drink3_btn.grid(column=3, row = 2,)


        self.drink4_btn = Button(self.main_frame, image=self.drink4_image, text= "Velocirocker", compound="top", bg="white", command = lambda:self.add_to_order("Drink 4"))
        self.drink4_btn.grid(column=4, row = 2)
        
        
        #MENU FRAME -------------------------------------------------------------------------------------------------------------------------- MENU FRAME 
        """create a menu frame for the drinks menu to be formated into """
        
        #Define menuy string/text
        self.menu_text = "1. Chupathingy | $7.50 \n Ginger, Lemon Tonic \n \n 2. Private Biscuit | $6.00 \n Raspberry, Cherry, Lightish Red (Pink) Lemonade \n \n 3.Captain Shamrock | $9.00 \n Blue Hawaiian Mocktail \n \n 4.Velocirockter | $5.50 \n  Mint, Mango, Green tea, on the rocks"        
        
        #make the menu frame 
        self.menu_frame = Frame(self.main_frame)
        self.menu_frame.grid(column=3,row=1, columnspan=2, padx=50)
        
        #Give menu frame text and relevant background image
        self.menu_label = Label(self.menu_frame, text=self.menu_text, justify="left", image = self.menu_image, compound="center", fg="white", font="Veranda 13", bg = "black")
        self.menu_label.grid(column=0, row = 1)
        
        
        #OPTIONS BAR ---------------------------------- ----------------------------- ---------------------------------- ----------------------------- ---------------------------------- OPTIONS BAR
        """create a side bar to display the order itself, and the buttons in it"""
        
        #make the side bar
        self.options_frame = Frame(root, bg="#333333")
        self.options_frame.grid(column=5, row = 1, sticky ="nsew", ipadx=30, ipady =35) #strerches fro, top to bottom

        #Make the order display box and title
        self.options_title = Label(self.options_frame, text="Order:",bg="#333333", fg = "white", font= "Veranda 14")
        self.options_title.pack()
        
        #ORDER FRAME --------------------------------------------- --------------------------------------------- ---------------------------------------------ORDER FRAME 
        """inside the options bar, make another frame to display the user's order in"""
        
        #make the frame
        self.order_box = Frame(self.options_frame, bg="white")
        self.order_box.pack(pady = 10, padx = 10, ipady = 70, fill = "x")
        
        #turn off pack propogation so frame doesn't expand when text is entered
        self.order_box.pack_propagate(0)
        
        #Set the order text to not display anything until configured later
        self.order_display = Label(self.order_box, text = "", bg = "white", font = "Veranda 13", justify = "left")
        self.order_display.pack()
        
        #OPTIONS BAR BUTTONS ----------------------------------------------------------------------------------------------------------------------------OPTIONS BAR BUTTONS 
        
        """inside the options bar, make a total display, name entry and label, print/confirm order, edit button, cancel button, help button, and exit button """
        #Total display
        self.total_display = Label(self.options_frame, text = f"Total: $0.00", bg="#333333", fg = "white", font="Veranda 13")
        self.total_display.pack()        
        
        
        #create entry box for order name
        self.name_entry = Entry(self.options_frame, font="Veranda 13",justify="center")
        self.name_entry.pack(ipadx = 10, ipady =15, side = TOP, pady = 5)         
        
        #Name for order entry box
        self.name_entry_label = Label(self.options_frame, text="Enter a Name for the order", bg="#333333", fg = "white", font="Veranda 13" )
        self.name_entry_label.pack(side = TOP)
        
        
        #print recipt button
        self.print_button = Button(self.options_frame, text = "Confirm Order/Print Receipt", font="Veranda 10", fg = "black", command = lambda: self.print_order())
        self.print_button.pack(ipadx = 15, ipady =15, side = TOP, pady = 10, )


        #edit order button
        self.edit_button = Button(self.options_frame, text = "Edit Order", fg = "black", command = lambda: self.edit_order())
        self.edit_button.pack(ipadx = 70, ipady =15, side = TOP, pady = 10,)        
        

        #Cancel order button
        self.cancel_button = Button(self.options_frame, text = "Cancel Order", font="Veranda 10", fg = "black", command = lambda: self.cancel_order())
        self.cancel_button.pack(ipadx = 55, ipady =15, side = TOP, pady = 10,)          
        
        
        #Help button
        self.info_button = Button(self.options_frame, text = "Help", fg = "black", command = lambda: self.display_help())
        self.info_button.pack(ipadx = 80, ipady =15, side = TOP, pady = 10,)
        
        #Exit program button
        self.exit_button = Button(self.options_frame, text = "Quit Menu", fg = "black", command=root.destroy)
        self.exit_button.pack(ipadx = 65, ipady =15, side = TOP, pady = 10,)          
         
        #BUTTON FUNCTIONS ---------------------------------------------------------------------------------------------------------------------------- BUTTON FUNCTIONS
        """create all button functions for each button """
    
    def add_to_order(self,drink_num):
        """add a drink to an order"""
        
        #define the drink being added using argument given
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
                
        #if the drink isn't in the order yet, add it to user order
        else:
            user_order.update({f"{self.drink}": 
                   {"Name":drinks_menu[f"{self.drink}"]["Name"],
                    "Price":drinks_menu[f"{self.drink}"]["Price"], 
                    "Amount":drinks_menu[f"{self.drink}"]["Amount"]} })        
    
        
        #Call both display functions (order and total) to update the visuals of the program
        self.total_display.configure(text = self.caclulate_total())
        self.order_display.configure(text = self.display_order())
        
    
    def caclulate_total(self):
        """calculate the orders current total, and configure the total display text to match"""
        
        #reset total to 0 to prevent previous totals from stacking inaccurately 
        total = 0
        
        #for drink in user order, set the varible to be the price times by the quantity of drinks, and add it to the total
        for drink in user_order:
            number = user_order[drink]["Amount"] * user_order[drink]["Price"]
            total += number
            
            #Update the total display to be the total just calculated.
            self.total_display.configure(text = f"Total: ${total:.2f}")
            
            
    def display_order(self):
        
        """update the display order text to display the users order neatly """
        
        #check if the order is empty, (due to the edit order menu) and set the displays to blank if it is.
        if user_order == {}:
            self.order_display.configure(text = "") 
            self.total_display.configure(text = "Total: $0.00")
            
        
        else: 
            
            #if the order isn't blank, for each drink in the order, format it, and add it to the text. (reset the string eachtime, once again to prevent inaccurate stacking) 
            string = " "
            for drink in user_order:
                order = f'\n{user_order[drink]["Amount"]}x. {user_order[drink]["Name"]} | ${user_order[drink]["Amount"] * user_order[drink]["Price"]:.2f}'
                string = string + order
                
                #update the text on the GUI to be the newly created order display 
                self.order_display.configure(text = string)
            
    
    def print_order(self):
        """print the order to a text file"""
        
        #get name for order from entry box
        name = self.name_entry.get()
        
        #Validate the entry isn't blank
        if name == "":
            #present user with the error if it is blank
            messagebox.showerror("showerror","Please input a name for your order")
            
        else:
        #once not blank, Validate the entry is a string of letters, contianing no numbers or other charectters
            if name.isalpha() == True:
                
                #once entry is alphabetical, check that the order itself isn't blank
                if user_order == {}:
                    messagebox.showerror("showerror","Please order at least one item")
                    
                else:
            #if entry and order pass ALL validation, write the recipt to text file, and wipe the order so a new one can be started
                    with open("receipt.txt", "w") as f:
                        f.write(f'Name: {name}, Order: {user_order},')
                    
                    #clear order and update display 
                    user_order.clear()
                    self.order_display.configure(text = "")
                    self.total_display.configure(text = "Total: $0.00")
                    
                    #Clear entry box
                    self.name_entry.delete(0, 'end')
                    messagebox.showinfo("showinfo",f"Order Confirmed! Thank you for your patronage at Donut's Mocktail Bar.")
                    
            #produce error for if entry conaitns numbers or charecetrs. 
            else: 
                messagebox.showerror("showerror","Order Names cannot contain numbers or special characters")
                self.name_entry.delete(0,'end')
            
    
    def cancel_order(self):
        """ Validate button input and cancel an order"""
        
        #make user confirm cacnelation
        result = messagebox.askyesno("askyesno", "Are you sure you want to cancel this order?")
        
        #if user clicks yes to cancel, clear order, update display, and display to user that the order has sucessfully been cancelled
        if result == True:
            user_order.clear()
            self.order_display.configure(text = "")
            self.total_display.configure(text = "Total: $0.00")
            
            messagebox.showinfo("showinfo",f"Order Canceled. ")
            
        #if user clicks no, do nothing, and keep order as is
        else: 
            print()
       

    def display_help(self):
        
        """display a help menu of information """
        
        #raise the main frame before creating the frame incase another menu has been opened first
        self.main_frame.tkraise()
        
        #define the information text
        
        info_text = f"""Hello & Welcome to Donuts (Mocktail) Bar! \n 
        - To add a drink to order, simply press on the button with that drink's label + image \n 
        - To delete, or restart your order, click the 'Cancel Order' button. \n 
        - To confirm your order, enter a name under the 'Enter Order Name' label, 
          then press the 'Confirm Order/Print Receipt' button 
          (This will also clear your order for a new entry)  \n
        - To exit the program, click the 'Quit Menu' Button \n 
        - To Edit your order, click the edit your order button, then 
          select the new amount of a selected drink in your order, 
          and press 'update qauntity'. 
          Remove the drink entierly by pressing 'remove drink'. \n
        - To close this window, press 'Okay'.
        """
        
        #Make frame for information to be formatted into
        
        self.help_box = Frame(self.root, bg = "#FCA2D8")
        self.help_box.grid(row = 1, column = 1, columnspan=4) 
        
        #create text display
        self.help_bubble = Label(self.help_box, text = info_text, anchor = 'nw', justify = 'left', image = self.help_image ,compound = "center", fg = "black", font = "Veranda 12 bold", bg = "#FCA2D8")
        self.help_bubble.grid(column =0, row=0,)
    
        #create exit help frame button, that brings the user back to the main menu
        self.done_button = Button(self.help_box, text = "Okay", fg = "black", font = "Veranda 13", command = lambda: self.main_frame.tkraise())
        self.done_button.grid(column = 0, row =2, ipady = 10, ipadx = 10, pady = 5)
                        
    
    def edit_order(self): 
        """allow user to edit the amount of each drink they've ordered, or remove drinks from their order"""
        
        #raise the main frame before creating the frame incase another menu has been opened first
        self.main_frame.tkraise()        
        
        #create the edit drink frame 
        self.edit_frame = Frame(self.root, bg = "white", highlightbackground="#FCA2D8", highlightthickness= 5)
        self.edit_frame.grid(row = 1, column = 1, columnspan=4) 
        
        #create edit drink label
        self.edit_label = Label(self.edit_frame, text = "Edit your order", anchor = 'n', fg = "black", font = "Veranda 12 bold", bg = "#FCA2D8")
        self.edit_label.grid(column =0, row=0, columnspan = 5, sticky = "we")
        
        #define a list, and then add the name of each drink in the users order to that list.
        self.options = []
        for drink in user_order:
            self.options.append(user_order[drink]["Name"])
        
        
        #create label for combo box of options
        self.drink_label = Label(self.edit_frame, text = "Select the drink you would like to edit.",  font = "Veranda 10", bg = "white")
        self.drink_label.grid(column = 0, columnspan =2, row = 1)
        
        #Create a combo boc using the list from before, and allow the user to select a drink to edit
        self.drink_entry = ttk.Combobox(self.edit_frame, state="readonly", font = "Veranda 12", values = self.options)
        self.drink_entry.grid(column = 0, columnspan =2, row = 2, pady = 5, padx = 10)
        
        
        #Create label for spin box of quantity selection
        self.amount_label = Label(self.edit_frame, text = "Set new quantity to:", font = "Veranda 10", bg = "white")
        self.amount_label.grid(column = 2, row = 1)
        
        #create spin box for selecting new quantity of the drink selected
        self.amount_box = Spinbox(self.edit_frame, from_ = 1, to = 10, width = 10)
        self.amount_box.grid(column = 2, row = 2, pady = 5, padx = 10)    
        
        
        #Create a button to remove the selected drink
        self.delete_button = Button(self.edit_frame, text = "Remove Drink",  font = "Veranda 13", command = lambda: [self.main_frame.tkraise(), self.remove_drink()])
        self.delete_button.grid(column =0, row = 3, ipady = 10, ipadx = 10, pady = 5, padx = 10)
        
        #create button to cancel the edit without doing anything
        self.exit_button = Button(self.edit_frame, text = "Cancel", fg = "black", font = "Veranda 13", command = lambda: self.main_frame.tkraise())
        self.exit_button.grid(column = 1, row =3, ipady = 10, ipadx = 10, pady = 5, padx = 10)                 
        
        #create a button to update the quantity of drink selected
        self.confirm_button = Button(self.edit_frame, text = "Update Quantity", fg = "black", font = "Veranda 13", command = lambda: [self.main_frame.tkraise(), self.update_amounts()])
        self.confirm_button.grid(column = 2, row =3, ipady = 10, ipadx = 10, pady = 5, padx = 10) 
        
    
    def update_amounts(self):
        """ update the quantity of a drink using the selections made in the edit menu """
        
        #using if loop, index through each drink avalible and then update quanities using the entry in the spinbox
        
        if self.drink_entry.get() == "Chupathingy":
            try:
                user_order["Drink 1"]["Amount"] = int(self.amount_box.get())
            except ValueError:
                messagebox.showinfo("showinfo","Please select a quantity")
                self.edit_frame.tkraise()

            
        elif self.drink_entry.get() == "Private Biscuit":
            try:
                user_order["Drink 2"]["Amount"] = int(self.amount_box.get())
            except ValueError:
                messagebox.showinfo("showinfo","Please select a quantity")
                self.edit_frame.tkraise()            

            
        elif self.drink_entry.get() == "Captain Shamrock":
            try:
                user_order["Drink 3"]["Amount"] = int(self.amount_box.get())
            except ValueError:
                messagebox.showinfo("showinfo","Please select a quantity")
                self.edit_frame.tkraise()            
            
            
        elif self.drink_entry.get() == "Velocirockter":
            try:
                user_order["Drink 4"]["Amount"] = int(self.amount_box.get())
            except ValueError:
                messagebox.showinfo("showinfo","Please select a quantity")
                self.edit_frame.tkraise()            
        
        
        #if the user hasn't selected a drink on thier order, display info, and keep edit frame avalible
        else: 
            messagebox.showinfo("showinfo","Please select a drink to edit")
            self.edit_frame.tkraise()
            
        #Call both display funtions to update totals and displays 
        self.total_display.configure(text = self.caclulate_total())
        self.order_display.configure(text = self.display_order())   
        
    def remove_drink(self):
        
        """remove the drink specifed in the edit menu """
        
        if self.drink_entry.get() == "Chupathingy":
            user_order.pop("Drink 1")
            
        elif self.drink_entry.get() == "Private Biscuit":
            user_order.pop("Drink 2")
       
        elif self.drink_entry.get() == "Captain Shamrock":
            user_order.pop("Drink 3")
           
        elif self.drink_entry.get() == "Velocirockter":
            user_order.pop("Drink 4")
        
        #if the user hasn't selected a drink on thier order, display info, and keep edit frame avalible
        else: 
            messagebox.showinfo("showinfo","Please select a drink to remove")
            self.edit_frame.tkraise()
            
       #Call both display funtions to update totals and displays
        self.total_display.configure(text = self.caclulate_total())
        self.order_display.configure(text = self.display_order())          
        
#RUN MAIN PROGRAM ===================================================================================================================== RUN MAIN PROGRAM

#To run GUI class, create root, and then deifine root as an object of the GUI class, the run root.
root = Tk()

MyApp = Bar_GUI(root)
root.mainloop()
