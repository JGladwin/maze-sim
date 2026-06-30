from tkinter import *
from tkinter import Tk, BOTH, Canvas
from geometry import Line

class Window:
    def __init__(self, width, height):
        self.__width: float = width
        self.__height: float = height
        self.__root = Tk()
        self.__canvas = Canvas(self.__root, width=self.__width, height=self.__height, background='gray75')
        #self.__running: bool = False
        self.__root.title("MazeSim")
        self.__canvas.grid(row=0, column=0, sticky="nsew")
        self.__root.bind("<Return>", self.close)

    def draw_line(self, line: Line, fill_colour: str) -> None:
        line.draw(self.__canvas, fill_colour)

    def redraw(self) -> None:
        self.__root.update_idletasks()
        self.__root.update()

    def wait_for_close(self) -> None:
        self.__root.mainloop()

    def close(self, *args: object, **kwargs: object) -> None:
        self.__root.quit()
