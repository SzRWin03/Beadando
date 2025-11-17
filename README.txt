Képkirakó (színes csempékkel) – SzE

Hallgató neve: Szász Ervin

Feladat rövid leírása:
Ez a Python program egy egyszerű képkirakó játékot valósít meg színes csempékkel.
A felhasználó létrehozhat új táblát a kívánt méretben, összekeverheti a csempéket, és kattintással cserélheti a csempéket. A játék célja, hogy a csempéket a helyes sorrendbe rakja.

Program felépítése

Indítás: main.py

Alapablak: root (tkinter Tk objektum)

Programnév / fő objektum: app (példány a SzePuzzleApp osztályból)

Futáskor a program a root ablakot hozza létre, és az app objektum kezeli a GUI-t és a logikát.

Modulok
1. main.py

Tartalmazza a GUI-t tkinter segítségével.

Fő osztály: SzePuzzleApp

Főbb függvények / metódusok:

__init__(self, master) – inicializálja a GUI-t, gombokat, canvas-t és a logikai osztályt

create_board(self) – létrehozza a csempéket, beállítja a színeket és a helyes sorrendet

_random_color() – statikus metódus, véletlenszerű színt generál

shuffle_tiles(self) – összekeveri a csempéket a logikai osztály segítségével

on_click(self, event) – kezeli a felhasználói kattintásokat, cseréli a csempéket

2. sze_mod_SzE.py

Saját modul a logikai réteghez (monogram SzE)

Főbb osztályok / függvények:

SzePuzzleLogic – kezeli a csempék indexeit és shuffle-t ad

__init__(self) – inicializálja a csempék listáját

set_tiles(self, indices) – beállítja a csempék helyes sorrendjét

shuffle(self) – visszaad egy véletlen sorrendet a csempékből