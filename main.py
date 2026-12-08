import tkinter as tk 
from api import search_books, filter_books_by_year, filter_books_by_author, filter_books_by_title 
from bookcard import BookCard
from liked_saved_window import LikedSavedWindow

class MainWindow:
    def __init__(self, master, db=None, user_id=None):
        self.master = master
        master.title("Your Book Corner")
        master.geometry("1250x900")

        self.db = db
        self.user_id = user_id

        self.cards = []
        self.cards_per_row = 5
        self.filter_choice = "Author"

        self.search_text = tk.StringVar() 
        self.filter_text = tk.StringVar() # this is the case for both the filter and the search 

        # this part for the search 
        #frame is a box where u can place widgets in
        self.top_frame = tk.Frame(master)
        self.top_frame.pack(fill = tk.X)

        liked_saved_button = tk.Button(self.top_frame, text="Liked and Saved", command=lambda: LikedSavedWindow(self.master, self.db, self.user_id))
        liked_saved_button.pack(side=tk.LEFT, padx=5)

        self.label = tk.Label(self.top_frame, text = "Your Book Corner")
        self.label.pack(side = tk.LEFT)

        #this is the typing box. 
        self.search_entry = tk.Entry(self.top_frame, textvariable=self.search_text)
        self.search_entry.pack(side = tk.LEFT)
        self.search_entry.bind("<Return>", self.search_clicked) # when u Press Enter the search will run 

        #this is the search button
        self.search_button = tk.Button(self.top_frame, text="Search", command=self.search_clicked)
        self.search_button.pack(side = tk.LEFT, padx=5)

        #for the filter
        self.filter_frame = tk.Frame(master)
        self.filter_frame.pack(fill = tk.X)

        #what the filter currently shows 
        self.filter_label = tk.Label(self.filter_frame, text = "Filter by: Author") #shows the current filter, currently filtering by title 
        self.filter_label.pack(side = tk.LEFT)

        self.author_button = tk.Button(self.filter_frame, text="Author", command=lambda: self.pick_filter("Author"))
        self.author_button.pack(side=tk.LEFT)

        self.title_button = tk.Button(self.filter_frame, text="Title", command=lambda: self.pick_filter("Title"))
        self.title_button.pack(side = tk.LEFT)

        self.date_button = tk.Button(self.filter_frame, text="Date", command=lambda: self.pick_filter("Date"))
        self.date_button.pack(side=tk.LEFT)

        # where the user types in the authors name or year. 
        self.filter_entry = tk.Entry(self.filter_frame, textvariable=self.filter_text) #sending it to filter_text
        self.filter_entry.pack(side = tk.LEFT)
        self.filter_entry.bind("<Return>", self.search_clicked)

        self.clear_button = tk.Button(self.filter_frame, text = "Clear", command=self.clear_clicked)
        self.clear_button.pack(side = tk.LEFT)

        #for where the book cards go 
        self.message_label = tk.Label(master, text="")
        self.message_label.pack()

        # scrollable canvas for the cards
        self.canvas = tk.Canvas(master)
        scrollbar = tk.Scrollbar(master, orient=tk.VERTICAL, command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=scrollbar.set)

        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.cards_frame = tk.Frame(self.canvas)
        self.canvas.create_window((0, 0), window=self.cards_frame, anchor=tk.NW)
        self.cards_frame.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))

    def pick_filter(self, choice): #records the filter 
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
            return filter_books_by_year(books, int(filter_text))

        elif self.filter_choice == "Title":
            return filter_books_by_title (books, filter_text)

        return books 

    def display_books(self, books):
        for card in self.cards:
            card.destroy()
        self.cards = []

        if len(books) == 0:
            self.message_label.config(text="No books found to match your result :()")
            return
        self.message_label.config(text="")

        row = 0
        column = 0 #row and column keep track of the empty spots in the grid
        for book in books:
            card = BookCard(self.cards_frame, book, self.db, self.user_id)
            card.grid(row=row, column=column, padx=5, pady=5)
            self.cards.append(card)

            column = column +1
            if column == self.cards_per_row:
                column = 0
                row = row + 1 
            # move to the next spot; after the last column it ceeates a new one

    def search_clicked(self, event=None):
        search = self.search_entry.get()

        results = search_books(search)
        results = self.filter_books(results)

        self.books = results
        self.display_books(results) # this acc shows them as cards 

    def clear_clicked(self):
        self.filter_text.set("") 


if __name__ == "__main__":
    root = tk.Tk()
    my_gui = MainWindow(root)
    root.mainloop()

