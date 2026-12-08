import tkinter as tk
from PIL import Image, ImageTk
from io import BytesIO

import api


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
    image.thumbnail(size, Image.Resampling.LANCZOS)  # Resize image and maintain aspect ratio
    return ImageTk.PhotoImage(image)


class BookCard(tk.Frame):

    def __init__(self, parent, book, db, user_id, on_change=None):
        super().__init__(parent, bd=1, relief="solid", padx=10, pady=10)

        self.book = book
        self.db = db
        self.user_id = user_id
        self.book_id = None 
        self.liked = False
        self.saved = False
        self.on_change = on_change

        #Book cover
        cover_label = tk.Label(self, text="No cover", width=15, height=8)
        cover_label.pack()
        photo = convert_to_cover(api.get_cover_info(book.cover_id))
        if photo is not None:
            cover_label.config(image=photo, text="", width=0, height=0)
            cover_label.image = photo 

        #Book title
        title = book.title if book.title else "Unknown title"
        title_label = tk.Label(self, text=title, font=("Arial", 12))
        title_label.pack()

        #Book authors
        authors = ", ".join(book.author) if book.author else "Unknown author"
        authors_label = tk.Label(self, text=authors)
        authors_label.pack()

        #Publication year
        year = book.publication_year if book.publication_year else "Year unknown"
        year_label = tk.Label(self, text=str(year))
        year_label.pack()

        #Like button
        self.like_button = tk.Button(self, text="Like", command=self.toggle_like)
        self.like_button.pack()

        #Save button
        self.save_button = tk.Button(self, text="Save", command=self.toggle_save)
        self.save_button.pack()

        book_id = db.get_book(book)
        if book_id is not None:
            self.book_id = book_id
            if db.is_liked(user_id, book_id):
                self.liked = True
                self.like_button.config(text="Liked")
            if db.is_saved(user_id, book_id):
                self.saved = True
                self.save_button.config(text="Saved")

    def toggle_like(self):
        if self.liked:
            self.db.remove_like(self.user_id, self.book_id)
            self.liked = False
            self.like_button.config(text="Like")
        else:
            self.book_id = self.db.add_like(self.user_id, self.book)
            self.liked = True
            self.like_button.config(text="Liked")
        if self.on_change:
            self.on_change()

    def toggle_save(self):
        if self.saved:
            self.db.remove_save(self.user_id, self.book_id)
            self.saved = False
            self.save_button.config(text="Save")
        else:
            self.book_id = self.db.add_save(self.user_id, self.book)
            self.saved = True
            self.save_button.config(text="Saved")
        if self.on_change:
            self.on_change()