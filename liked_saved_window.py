import tkinter as tk

from bookcard import BookCard

CARDS_PER_ROW = 4

class LikedSavedWindow(tk.Toplevel):

    def __init__(self, parent, db, user_id):
        super().__init__(parent)
        self.db = db
        self.user_id = user_id

        self.cards = []
        self.curr_view = "liked" 

        self.title("Liked and Saved Books")

        #Title
        title_label = tk.Label(self, text="Your Books", font=("Arial", 16))
        title_label.pack()

        #Button row
        button_frame = tk.Frame(self)
        button_frame.pack()

        liked_button = tk.Button(button_frame, text="Liked", command=self.show_liked)
        liked_button.pack(side=tk.LEFT, padx=5)

        saved_button = tk.Button(button_frame, text="Saved", command=self.show_saved)
        saved_button.pack(side=tk.LEFT, padx=5)

        #Message label
        self.message_label = tk.Label(self, text="")
        self.message_label.pack()

        #Scrollable canvas for the cards
        self.canvas = tk.Canvas(self)
        scrollbar = tk.Scrollbar(self, orient=tk.VERTICAL, command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=scrollbar.set)

        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        #Frame where the cards go
        self.cards_frame = tk.Frame(self.canvas)
        self.canvas.create_window((0, 0), window=self.cards_frame, anchor=tk.NW)
        self.cards_frame.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))

        #Start by showing the liked books
        self.show_liked()

    def show_liked(self):
        self.curr_view = "liked"
        self.show_books(self.db.get_liked_books(self.user_id))

    def show_saved(self):
        self.curr_view = "saved"
        self.show_books(self.db.get_saved_books(self.user_id))

    def refresh(self):
        if self.curr_view == "liked":
            self.show_liked()
        else:
            self.show_saved()

    def card_changed(self):
        card_gone = ((self.curr_view == "liked" and not self.db.is_liked(self.user_id, self.book_id)) or
                      (self.curr_view == "saved" and not self.db.is_saved(self.user_id, self.book_id)))
        if card_gone:
            self.after(10, self.refresh)

    def show_books(self, books):
        #Remove the old cards
        for card in self.cards:
            card.destroy()

        self.cards = []

        if len(books) == 0:
            self.message_label.config(text="Nothing here yet")
            return
        self.message_label.config(text="")

         #Put the cards in a grid
        row = 0
        column = 0

        for book in books:
            #Make the card and put it in the next free spot
            card = BookCard(self.cards_frame, book, self.db, self.user_id, on_change=self.card_changed)
            card.grid(row=row, column=column, padx=5, pady=5)

            self.cards.append(card)

            #Move over one spot
            column = column + 1

            if column == CARDS_PER_ROW:
                column = 0
                row = row + 1