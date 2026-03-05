# import tkinter for creating GUI apps
import tkinter as tk
from tkinter import filedialog,messagebox

# for basic structure
structure=tk.Tk()
structure.title("Text Editor")
structure.geometry("800x600")
structure.resizable(True,True)

# create text area
text=tk.Text(
    structure,
    wrap=tk.WORD,
    font=("helvetica",18)
)
text.pack(expand=True,fill=tk.BOTH)


#main logic starts

# function-1 to create a new file
def new_file():
     text.delete(1.0,tk.END)

 # to open a new file
def open_file():   
     #open file dialogue
     file_path=filedialog.askopenfilename(
          defaultextension=".txt",
          filetypes=[("text files","*.txt")]
     )

     if file_path:
          # if we get the file_path then open it
          with open(file_path,"r") as file:
               # if we want to open a new file then we have to clear the old text
               text.delete(1.0,tk.END)
               text.insert(tk.END,file.read())


# function 3: to save the file:
def save_file():
     # open save file dialog: now here also we have to give the path where user want to save the file
     file_path=filedialog.asksaveasfilename(
          defaultextension=".txt",
          filetypes=[("text files","*.txt")]
            
     )
     if file_path:
          with open(file_path,"w") as file:
               file.write(text.get(1.0,tk.END))# because to save all the content as it is  which we have written
                
     messagebox.showinfo("info","file saved succesfully")

# menu bar
mainmenu = tk.Menu(structure) 
structure.config(menu=mainmenu)
file_menu=tk.Menu(mainmenu)
#new,open,save,exit file 
#add file menu to menu bar
mainmenu.add_cascade(label="File",menu=file_menu)

file_menu.add_command(label="New",command=new_file)
file_menu.add_command(label="Open",command=open_file)
file_menu.add_command(label="save",command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit",command=structure.quit)






# starts and keep the window open
structure.mainloop()
