import tkinter as tk 
from api import search_books, filter_books_by_year, filter_books_by_author

class MainWindow:
    def __init__(self, master):
        self.master = master
        master.title("Your Book Corner")
        master.geometry("700x500")

        self.books = []
        self.saved_books = []
        self.filter_choice_title = "Title"
        self.filter_choice_author = "Author"
        self.filter_choice_date = "Date" 

        self.top_frame = tk.Frame(master)
        self.top_frame.pack(fill = tk.X)# streches it sideways across the whole window, in the horizontal direction
        self.label = tk.Label(self.top_frame, text = "")
        
        self.label = tk.Label(self.top_frame, text = "Your Book Corner")
        self.label.pack(side = tk.LEFT)

        self.search_entry = tk.Entry(self.top_frame)
        self.search_entry.pack(side = tk.LEFT)

        #for the filter
        self.filter_frame = tk.Frame(master)
        self.filter_frame.pack(fill = tk.X)

        self.filter_label = tk.Label(self.filter_frame, text = "Author") #shows the current filter, currently filtering by title 
        self.filter_label.packl(side = tk.LEFT)

        self.filter_entry = tk.Entry(self.filter_frame)
        self.filter_entry.pack(side = tk.LEFT)

        self.clear_button = tk.Button(self.filter_frame, text = "Clear", command=clicked)
        self.clear_button.pack(side = tk.LEFT)

    def pick_filter(self, choice):
        self.filter_choice = choice
        self.filter_label.config(text="Filter by: " + choice)

    def filter_books(self, books):
        filter_text = self.filter_entry.get()

        if filter_text == "":
            return books

        if self.filter_choice == "Author":
            return filter_books_by_author(books, filter_text)

        elif self.filter_choice == "Date":
            if not filter_text.isdigit():
                print("Date must be a number, like 2026")
                return books

        if self.filter_choice == "Title":
            return filter_books_by_title(books, filter_text)

        return books 

    def search_clicked(self):
        search = self.search_ebtry.get()

        results = search_books(search)
        results = self.filter_books(results)

        self.books = results
        display_books(results)

    def clear_clicked(self):
        self.filter_entry.reset()

root = tk.Tk()
my_gui = MainWindow(root)
root.mainloop()
            



        


