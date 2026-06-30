class Point:
    def __init__(self, x: float, y: float):
        self.x: float = x
        self.y: float = y

class Line:
    def __init__(self, start_point: Point, end_point: Point):
        self.__start_point: Point = start_point
        self.__end_point: Point = end_point

    def draw(self, canvas: Canvas, fill_colour: str) -> None:
        canvas.create_line(self.__start_point.x, self.__start_point.y, self.__end_point.x, self.__end_point.y, fill=fill_colour, width=2)

class Cell:
    def __init__(self, window: Window):
        self.__has_left_wall: bool = True
        self.__has_right_wall: bool = True
        self.__has_top_wall: bool = True
        self.__has_bottom_wall: bool = True
        self.__x1: float = -1.0
        self.__x2: float = -1.0
        self.__y1: float = -1.0
        self.__y2: float = -1.0
        self.__win:Window = window

    def draw(self, x1: float, y1: float, x2: float, y2: float) -> None:
        # top left to bottom right position of a quad
        self.__x1 = x1
        self.__y1 = y1
        self.__x2 = x2
        self.__y2 = y2
        self.__wall_color = "black"

        if self.__has_left_wall:
            self.__win.draw_line(Line(Point(self.__x1, self.__y1), Point(self.__x1, self.__y2)), self.__wall_color)
        if self.__has_top_wall:
            self.__win.draw_line(Line(Point(self.__x1, self.__y1), Point(self.__x2, self.__y1)), self.__wall_color)
        if self.__has_right_wall:
            self.__win.draw_line(Line(Point(self.__x2, self.__y1), Point(self.__x2, self.__y2)), self.__wall_color)
        if self.__has_bottom_wall:
            self.__win.draw_line(Line(Point(self.__x1, self.__y2), Point(self.__x2, self.__y2)), self.__wall_color)

    def draw_move(self, to_cell: "Cell", undo: bool = False) -> None:
        cell_center_x = (self.__x1 + self.__x2) / 2
        cell_center_y = (self.__y1 + self.__y2) / 2
        to_cell_center_x = (to_cell.__x1 + to_cell.__x2) / 2
        to_cell_center_y = (to_cell.__y1 + to_cell.__y2) / 2
        if undo:
            self.__win.draw_line(Line(Point(cell_center_x, cell_center_y), Point(to_cell_center_x, to_cell_center_y)), "red")
        else:
            self.__win.draw_line(Line(Point(cell_center_x, cell_center_y), Point(to_cell_center_x, to_cell_center_y)), "grey")
