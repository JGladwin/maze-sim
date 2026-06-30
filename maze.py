from geometry import Cell
import time, random

class Maze:
    def __init__(self, x1: int, y1: int, num_rows: int, num_cols: int, cell_size_x: float, cell_size_y: float, win: Window = None, seed: int = None) -> None:
        self.__x1: int = x1
        self.__y1: int = y1
        self.__num_rows: int = num_rows
        self.__num_cols: int = num_cols
        self.__cell_size_x: float = cell_size_x
        self.__cell_size_y: float = cell_size_y
        self.__win: Window | None = win
        self.__cells: list = []
        if seed is not None:
            random.seed(seed)
        self.__create_cells()
        self.__break_entrance_and_exit()
        self.__break_walls_r(0, 0)
        self.__reset_cells_visited()

    def __create_cells(self):
        for i in range(self.__num_rows):
            row = []
            for j in range(self.__num_cols):
                if self.__win:
                    row.append(Cell(self.__win))
                else:
                    # just updating logic without window
                    row.append(Cell())
            self.__cells.append(row)
        for i in range(self.__num_rows):
            for j in range(self.__num_cols):
                self.__draw_cell(i, j)

    def __draw_cell(self, i: int, j: int) -> None:
        x1 = self.__x1 + (j * (self.__cell_size_x))
        y1 = self.__y1 + (i * (self.__cell_size_y))
        self.__cells[i][j].draw(x1, y1, x1 + self.__cell_size_x, y1 + self.__cell_size_y)
        self.__animate()

    def __animate(self) -> None:
        if self.__win:
            self.__win.redraw()
            time.sleep(0.05)

    def __break_entrance_and_exit(self):
        if self.__num_rows > 0 and self.__num_cols > 0:
            entrance_indices = (0, 0)
            exit_indices = (self.__num_rows - 1, self.__num_cols - 1)
            self.__cells[entrance_indices[0]][entrance_indices[1]].has_top_wall = False
            self.__cells[exit_indices[0]][exit_indices[1]].has_bottom_wall = False
            self.__draw_cell(entrance_indices[0], entrance_indices[1])
            self.__draw_cell(exit_indices[0], exit_indices[1])

    def __break_walls_r(self, i: int, j: int) -> None:
        if self.__num_rows > 0 and self.__num_cols > 0:
            self.__cells[i][j].visited = True
            while(True):
                to_visit = []
                if i > 0 and not self.__cells[i-1][j].visited:                          # top
                    to_visit.append((i-1, j))
                if j < self.__num_cols - 1 and not self.__cells[i][j+1].visited:        # right
                    to_visit.append((i, j+1))
                if i < self.__num_rows - 1 and not self.__cells[i+1][j].visited:        # bottom
                    to_visit.append((i+1, j))
                if j > 0 and not self.__cells[i][j-1].visited:                          # left
                    to_visit.append((i, j-1))

                if len(to_visit) > 0:
                    chosen_cell_x, chosen_cell_y = to_visit[random.randrange(0, len(to_visit))]
                    if chosen_cell_x < i:                                                   # top
                        self.__cells[i][j].has_top_wall = False
                        self.__cells[chosen_cell_x][chosen_cell_y].has_bottom_wall = False
                    elif chosen_cell_x > i:                                                 # bottom
                        self.__cells[i][j].has_bottom_wall = False
                        self.__cells[chosen_cell_x][chosen_cell_y].has_top_wall = False
                    elif chosen_cell_y < j:                                                 # left
                        self.__cells[i][j].has_left_wall = False
                        self.__cells[chosen_cell_x][chosen_cell_y].has_right_wall = False
                    else:                                                                   # right
                        self.__cells[i][j].has_right_wall = False
                        self.__cells[chosen_cell_x][chosen_cell_y].has_left_wall = False
                    self.__break_walls_r(chosen_cell_x, chosen_cell_y)
                else:
                    self.__draw_cell(i, j)
                    break

    def __reset_cells_visited(self) -> None:
        for i in range(self.__num_rows):
            for j in range(self.__num_cols):
                self.__cells[i][j].visited = False

    def solve(self) -> bool:
        return self.__solve_r()

    def __solve_r(self, i: int = 0, j: int = 0) -> bool:
        self.__animate()
        self.__cells[i][j].visited = True
        if i == self.__num_rows - 1 and j == self.__num_cols - 1:
            return True

        #If there is a cell in that direction, there is no wall blocking you, and that cell hasn't been visited:
        if not self.__cells[i][j].has_top_wall and i > 0 and not self.__cells[i-1][j].visited:                              # top
            self.__cells[i][j].draw_move(self.__cells[i-1][j])
            if self.__solve_r(i-1, j):
                return True
            else:
                self.__cells[i][j].draw_move(self.__cells[i-1][j], True)

        if not self.__cells[i][j].has_right_wall and j < self.__num_cols - 1 and not self.__cells[i][j+1].visited:          # right
            self.__cells[i][j].draw_move(self.__cells[i][j+1])
            if self.__solve_r(i, j+1):
                return True
            else:
                self.__cells[i][j].draw_move(self.__cells[i][j+1], True)

        if not self.__cells[i][j].has_bottom_wall and i < self.__num_rows - 1 and not self.__cells[i+1][j].visited:         # bottom
            self.__cells[i][j].draw_move(self.__cells[i+1][j])
            if self.__solve_r(i+1, j):
                return True
            else:
                self.__cells[i][j].draw_move(self.__cells[i+1][j], True)

        if not self.__cells[i][j].has_left_wall and j > 0 and not self.__cells[i][j-1].visited:                             # left
            self.__cells[i][j].draw_move(self.__cells[i][j-1])
            if self.__solve_r(i, j-1):
                return True
            else:
                self.__cells[i][j].draw_move(self.__cells[i][j-1], True)

        return False
