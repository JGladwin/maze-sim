from main import Window
from geometry import Line, Point, Cell
from maze import Maze

print("Test 1")
window = Window(400,600)
window.draw_line(Line(Point(10, 20), Point(30, 50)), "red")
window.wait_for_close()

print("Test 2")
window = Window(600,600)
cell = Cell(window)
cell.draw(0, 0, 10, 10)
cell.draw(10, 10, 20, 20)
cell.draw(50, 50, 40, 40)
cell.draw(20, 10, 30, 20)
window.wait_for_close()

print("Test 3")
window = Window(800,600)
cell1 = Cell(window)
cell2 = Cell(window)
cell3 = Cell(window)
cell4 = Cell(window)
cell1.draw(50, 50, 100, 100)
cell2.draw(100, 50, 150, 100)
cell3.draw(100, 100, 150, 150)
cell4.draw(150, 50, 200, 100)
cell1.draw_move(cell2, True)
cell2.draw_move(cell4, True)
cell4.draw_move(cell2, False)
cell2.draw_move(cell3, True)
window.wait_for_close()

print("Test 4")
window = Window(800,600)
maze = Maze(5, 5, 10, 10, 50, 50, window)
window.wait_for_close()

print("Test 5")
window = Window(800,600)
maze = Maze(5, 5, 10, 5, 50, 50, window, seed=0)
window.wait_for_close()
