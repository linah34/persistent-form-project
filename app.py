import tkinter as tk
from tkinter import messagebox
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

# NOTES FOR UI:
"""
for the search bar filters, we can create a function that takes in the list of Book objects and filters them based on the user's input for year or author. This can be done using the filter_books_by_year and filter_books_by_author functions defined in api.py.
for thumbnail covers, we can use the get_cover_info function to fetch the cover image for each book and then convert it using the convert_to_cover function. 

so like, for loop through the list of Book objects, get the cover_id for each book, fetch the cover image using get_cover_info, and then convert it to a PhotoImage using convert_to_cover. Then we can display the PhotoImage in the UI alongside the book details.
"""