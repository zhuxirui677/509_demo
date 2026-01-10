from problems.tic_tac_toe.models.board import Board



def test_row_win():
    b = Board()
    b.grid = [
        ["X", "X", "X"],
        [" ", " ", " "],
        [" ", " ", " "],
    ]
    assert b.check_winner() == "X"

def test_col_win():
    b = Board()
    b.grid = [
        ["O", " ", " "],
        ["O", " ", " "],
        ["O", " ", " "],
    ]
    assert b.check_winner() == "O"

def test_diag_win():
    b = Board()
    b.grid = [
        ["X", "O", " "],
        ["O", "X", " "],
        [" ", " ", "X"],
    ]
    assert b.check_winner() == "X"

def test_anti_diag_win():
    b = Board()
    b.grid = [
        [" ", " ", "O"],
        [" ", "O", " "],
        ["O", " ", " "],
    ]
    assert b.check_winner() == "O"

def test_tie():
    b = Board()
    b.grid = [
        ["X", "O", "X"],
        ["O", "O", "X"],
        ["X", "X", "O"],
    ]

    assert b.check_winner() in ("", "tie")
