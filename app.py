import tkinter as tk
from tkinter import messagebox, Tk, Label, Button, LEFT, RIGHT
from api import search_books, filter_books_by_year, filter_books_by_author, get_cover_info

from PIL import Image, ImageTk
from io import BytesIO

def convert_to_cover(content, size=(200, 300)):
    """
    Convert binary content of an image to a Tkinter PhotoImage.

    param content: The binary content of the image.
    param size: A tuple specifying the desired size (width, height).
    return: A Tkinter PhotoImage object.
    """
    # https://stackoverflow.com/questions/65635835/displaying-image-from-url-in-python-tkinter 
    if content is None:
        return None
    image = Image.open(BytesIO(content))
    image.thumbnail(size, Image.ANTIALIAS)  # Resize image and maintain aspect ratio
    return ImageTk.PhotoImage(image)

class Window:
    def __init__(self, master):
        self.master = master
        master.title("Welcome to your Book Corner!")
        master.geometry("700x450")

        self.username_label = Label(master, text="Please Enter your Username")
        self.label.pack()

        self.usernamebutton = Button(master, text="Username", command=self.clicked)
        self.usernamebutton.pack(side=LEFT)

        self.passworld_label = Label(master, text="Please Enter your Password")
        self.label.pack()
        
        self.passwordbutton = Button(master, text="Password", command=self.clicked)
        self.passwordbutton.pack(side=LEFT)

root = Tk()
my_gui = Window(root)
root.mainloop()



# NOTES FOR UI:
"""
for the search bar filters, we can create a function that takes in the list of Book objects and filters them based on the user's input for year or author. This can be done using the filter_books_by_year and filter_books_by_author functions defined in api.py.
for thumbnail covers, we can use the get_cover_info function to fetch the cover image for each book and then convert it using the convert_to_cover function. 

so like, for loop through the list of Book objects, get the cover_id for each book, fetch the cover image using get_cover_info, and then convert it to a PhotoImage using convert_to_cover. Then we can display the PhotoImage in the UI alongside the book details.
"""