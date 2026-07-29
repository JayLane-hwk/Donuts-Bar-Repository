#Version one of my complex coding assesment code for a mocktail bar for the fictonal charecter from red vs blue

from tkinter import *
#import json
from PIL import Image#, ImageTK

#set up blank dictonary for drinks menu
drinks_menu = { }


"""
#create quiz using json files 
with open("DrinksMenu.json") as f:
    data = json.load(f)

for key,value in data.items():
    drinks_menu.update({key:value})
    
"""

display_menu = "1. Chupathingy | $7.50 \n Ginger, Lemon Tonic \n \n 2. Private Biscut | $6.00 \n Raspberry, Cherry, Lightish Red (Pink) Lemonade \n \n 3.Captain Shamrock | $9.00 \n Blue Hawaiian Mocktail \n \n 4.Velocirockter | $5.50 \n  Mint, Mango, Green tea, on the rocks"


class Bar_GUI:
    #make class containing all GUI elements 

    def __init__(self, root):
        
        #Define root/ window and that windows title
        self.root = root
        self.root.title("Donut's (Mocktail) Bar")
        root.geometry("800x400")
        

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
        
        
        #Create main frame to align buttons into
        
        main_frame = Frame(root)
        main_frame.grid(column=0,row=0, columnspan = 5)
        
        
        
        
        #MAKE COLUMNS 1 - 4 thinner so all the drinks fit together nicley, and the menu can fit on column 5 nicely
        
        root.columnconfigure(1, minsize=100)
        
        
        
        
        
        
        
        main_background = Label(main_frame, image=self.main_image)
        main_background.grid(column=0,row=0,columnspan=4, rowspan=3)
        
        #Create drink buttons using images established ---------
        
        self.drink1_btn = Button(main_frame, image=self.drink1_image)
        self.drink1_btn.grid(column=0, row = 1)
      
        self.drink2_btn = Button(main_frame, image=self.drink2_image)
        self.drink2_btn.grid(column=1, row = 1)

        self.drink3_btn = Button(main_frame, image=self.drink3_image)
        self.drink3_btn.grid(column=2, row = 1,)

        self.drink4_btn = Button(main_frame, image=self.drink4_image)
        self.drink4_btn.grid(column=3, row = 1)
        
        
        
        
        #create frame for the drinks menu to be packed into ----------
        
        menu_frame = Frame(main_frame)
        menu_frame.grid(column=4,row=0)
        
        self.menu_label = Label(menu_frame, text=display_menu, justify="left", image = self.menu_image, compound="center", fg="white")
        self.menu_label.grid(column=0, row = 0, padx=20)
        
        
        #OPTIONS BAR ---------------------------------- ----------------------------- 
        #create a side bar to display the order itself, and the buttons in it

        #make the side bar
        options_frame = Frame(root, bg="#333333")
        options_frame.grid(column=6, row = 0, sticky ="nsew", ipadx=50, ipady =35) #strerches fro, top to bottom

        #Make the order display box and title
        options_title = Label(options_frame, text="Order:",bg="#333333", fg = "white", font= "Veranda 14")
        options_title.pack()

        order_display = Label(options_frame, text = "")
        order_display.pack(pady = 10, padx = 10, ipady = 100, fill = "x")

        #Make the buttons for the user in the option frame

        #print recipt button
        print_button = Button(options_frame, text = "Print Receipt")
        print_button.pack()

        #Cancel order button
        cancel_button = Button(options_frame, text = "Cancel Order")
        cancel_button.pack()

        #Total display
        total_display = Label(options_frame, text = "Total:", bg="#333333", fg = "white")
        total_display.pack()
        
        
    
            
            
            
    #def add_item(self):
    
            #self.order = { }
            #value = 
            #self.order.update({f"Drink {value}"})
            
            
            
            
            
    





        
#Main program ------------

root = Tk()

MyApp = Bar_GUI(root)
root.mainloop()

print(drinks_menu)