from window import Window
from geometry import Cell
from maze import Maze
from config import SCREEN_HEIGHT, SCREEN_WIDTH, MAZE_ROW_COUNT, MAZE_COL_COUNT

if __name__ == "__main__":
    window = Window(SCREEN_HEIGHT, SCREEN_WIDTH)
    maze = Maze(5, 5, MAZE_ROW_COUNT, MAZE_COL_COUNT, 50, 50, window)
    maze.solve()
    window.wait_for_close()
