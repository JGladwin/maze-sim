from geometry import Cell
import time

class Maze:
    def __init__(self, x1: int, y1: int, num_rows: int, num_cols: int, cell_size_x: float, cell_size_y: float, win: Window) -> None:
        self.__x1 = x1
        self.__y1 = y1
        self.__num_rows = num_rows
        self.__num_cols = num_cols
        self.__cell_size_x = cell_size_x
        self.__cell_size_y = cell_size_y
        self.__win = win
        self.__cells = []
        self.__create_cells()

    def __create_cells(self):
        for i in range(self.__num_rows):
            row = []
            for j in range(self.__num_cols):
                row.append(Cell(self.__win))
            self.__cells.append(row)
        for i in range(self.__num_rows):
            for j in range(self.__num_cols):
                self.__draw_cell(i, j)

    def __draw_cell(self, i, j):
        x1 = self.__x1 + (j * (self.__cell_size_x))
        y1 = self.__y1 + (i * (self.__cell_size_y))
        self.__cells[i][j].draw(x1, y1, x1 + self.__cell_size_x, y1 + self.__cell_size_y)
        self.__animate()

    def __animate(self):
        if self.__win is None:
            return
        self.__win.redraw()
        time.sleep(0.05)
