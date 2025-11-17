import tkinter as tk
from tkinter import Frame, Button, Label, Entry
from random import randint
from sze_mod_SzE import SzePuzzleLogic

CANVAS_SIZE = 600


class SzePuzzleApp:
    def __init__(self, master):
        self.master = master
        master.title('Képkirakó (színes csempék) - SzE')

        self.frame = Frame(master)
        self.frame.pack(padx=10, pady=10)

        self.canvas = tk.Canvas(
            self.frame, width=CANVAS_SIZE, height=CANVAS_SIZE, bg='white'
        )
        self.canvas.grid(row=0, column=0, columnspan=4)

        Label(self.frame, text='Grid N:').grid(row=1, column=0, sticky='e')
        self.size_entry = Entry(self.frame, width=3)
        self.size_entry.insert(0, '3')
        self.size_entry.grid(row=1, column=1, sticky='w')

        Button(self.frame, text='Új tábla', command=self.create_board).grid(
            row=1, column=2
        )
        Button(self.frame, text='Shuffle', command=self.shuffle_tiles).grid(
            row=1, column=3
        )

        # state
        self.n = 3
        self.tile_size = CANVAS_SIZE // self.n
        self.tiles = []
        self.logic = SzePuzzleLogic()
        self.selection = None

        # bind click
        self.canvas.bind('<Button-1>', self.on_click)

        # create initial board
        self.create_board()

    def create_board(self):
        self.canvas.delete('all')
        try:
            n = max(2, int(self.size_entry.get() or 3))
        except ValueError:
            n = 3
            self.size_entry.delete(0, 'end')
            self.size_entry.insert(0, '3')
        self.n = n
        self.tile_size = CANVAS_SIZE // self.n
        self.tiles = []

        total = self.n * self.n
        colors = [self._random_color() for _ in range(total)]
        idx = 0
        for r in range(self.n):
            for c in range(self.n):
                x0 = c * self.tile_size
                y0 = r * self.tile_size
                x1 = x0 + self.tile_size
                y1 = y0 + self.tile_size
                color = colors[idx]
                rect = self.canvas.create_rectangle(
                    x0, y0, x1, y1, fill=color, outline='black'
                )
                text = self.canvas.create_text(
                    x0 + self.tile_size / 2,
                    y0 + self.tile_size / 2,
                    text=str(idx + 1),
                    font=('Helvetica', int(self.tile_size / 4), 'bold'),
                )
                self.tiles.append(
                    {
                        'rect': rect,
                        'text': text,
                        'correct_index': idx,
                        'cur_index': idx,
                        'color': color,
                    }
                )
                idx += 1

        self.logic.set_tiles([t['correct_index'] for t in self.tiles])
        self.selection = None

    @staticmethod
    def _random_color():
        r = randint(80, 230)
        g = randint(80, 230)
        b = randint(80, 230)
        return f'#{r:02x}{g:02x}{b:02x}'

    def shuffle_tiles(self):
        if not self.tiles:
            return
        order = self.logic.shuffle()
        for pos, correct_idx in enumerate(order):
            for item in self.tiles:
                if item['correct_index'] == correct_idx:
                    item['cur_index'] = pos
                    r = pos // self.n
                    c = pos % self.n
                    x0 = c * self.tile_size
                    y0 = r * self.tile_size
                    x1 = x0 + self.tile_size
                    y1 = y0 + self.tile_size
                    self.canvas.coords(item['rect'], x0, y0, x1, y1)
                    self.canvas.coords(
                        item['text'], x0 + self.tile_size / 2, y0 + self.tile_size / 2
                    )
                    break
        self.selection = None
        self.canvas.delete('selection_rect')

    def on_click(self, event):
        clicked = self.canvas.find_closest(event.x, event.y)
        if not clicked:
            return
        cid = clicked[0]
        item = None
        for t in self.tiles:
            if t['rect'] == cid or t['text'] == cid:
                item = t
                break
        if item is None:
            return

        if self.selection is None:
            self.selection = item
            pos = item['cur_index']
            r = pos // self.n
            c = pos % self.n
            x0 = c * self.tile_size
            y0 = r * self.tile_size
            x1 = x0 + self.tile_size
            y1 = y0 + self.tile_size
            self.canvas.delete('selection_rect')
            self.canvas.create_rectangle(
                x0 + 3, y0 + 3, x1 - 3, y1 - 3, outline='red', width=4, tags=('selection_rect',)
            )
        else:
            if self.selection is item:
                self.selection = None
                self.canvas.delete('selection_rect')
                return
            a = self.selection
            b = item
            a_pos = a['cur_index']
            b_pos = b['cur_index']
            a['cur_index'], b['cur_index'] = b_pos, a_pos
            for it in (a, b):
                r = it['cur_index'] // self.n
                c = it['cur_index'] % self.n
                x0 = c * self.tile_size
                y0 = r * self.tile_size
                x1 = x0 + self.tile_size
                y1 = y0 + self.tile_size
                self.canvas.coords(it['rect'], x0, y0, x1, y1)
                self.canvas.coords(it['text'], x0 + self.tile_size / 2, y0 + self.tile_size / 2)
            self.selection = None
            self.canvas.delete('selection_rect')


if __name__ == "__main__":
    root = tk.Tk()
    app = SzePuzzleApp(root)
    root.mainloop()
