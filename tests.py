import unittest
from maze import Maze

class Tests(unittest.TestCase):
    def test_maze_create_cells_1(self):
        num_cols = 0
        num_rows = 0
        m1 = Maze(0, 0, num_rows, num_cols, 10, 10)
        self.assertEqual(len(m1._Maze__cells), 0)

    def test_maze_create_cells_2(self):
        num_cols = 1
        num_rows = 1
        m1 = Maze(0, 0, num_rows, num_cols, 10, 10)
        self.assertEqual(len(m1._Maze__cells), num_rows)
        self.assertEqual(len(m1._Maze__cells[0]), num_cols)

    def test_maze_create_cells_3(self):
        num_cols = 5
        num_rows = 5
        m1 = Maze(0, 0, num_rows, num_cols, 10, 10)
        self.assertEqual(len(m1._Maze__cells), num_rows)
        self.assertEqual(len(m1._Maze__cells[0]), num_cols)

    def test_maze_create_cells_4(self):
        num_cols = 12
        num_rows = 10
        m1 = Maze(0, 0, num_rows, num_cols, 10, 10)
        self.assertEqual(len(m1._Maze__cells), num_rows)
        self.assertEqual(len(m1._Maze__cells[0]), num_cols)

    def test_maze_create_cells_5(self):
        num_cols = 1
        num_rows = 50
        m1 = Maze(0, 0, num_rows, num_cols, 10, 10)
        self.assertEqual(len(m1._Maze__cells), num_rows)
        self.assertEqual(len(m1._Maze__cells[0]), num_cols)

    def test_maze_create_cells_6(self):
        num_cols = 50
        num_rows = 1
        m1 = Maze(0, 0, num_rows, num_cols, 10, 10)
        self.assertEqual(len(m1._Maze__cells), num_rows)
        self.assertEqual(len(m1._Maze__cells[0]), num_cols)

    def test_maze_break_entrance_and_exit(self):
        num_cols = 5
        num_rows = 10
        m1 = Maze(0, 0, num_rows, num_cols, 10, 10)
        self.assertFalse(m1._Maze__cells[0][0].has_top_wall)
        self.assertFalse(m1._Maze__cells[9][4].has_bottom_wall)

    def test_maze_reset_cells_visited(self):
        num_cols = 5
        num_rows = 10
        m1 = Maze(0, 0, num_rows, num_cols, 10, 10)
        all_cells_visited_reset: bool = True
        for row in m1._Maze__cells:
            for cell in row:
                if cell.visited:
                    all_cells_visited_reset = False
                    break
        self.assertTrue(all_cells_visited_reset)

if __name__ == "__main__":
    unittest.main()
