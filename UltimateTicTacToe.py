import turtle

### Global Constants ###
screen = turtle.Screen()
screen.setup(width=800, height=800)
screen.tracer(0)

drawer = turtle.Turtle()
drawer.hideturtle()
drawer.speed(0)

CELL_SIZE = 50
BOARD_SIZE = 9 * CELL_SIZE  # 9 cells * 50 px = 450 px
ORIGIN_X = -BOARD_SIZE/2    # -225
ORIGIN_Y = BOARD_SIZE/2     # 225

# big_board is a 3x3 grid of mini-boards, each mini-board is 3x3 cells.
# big_board[big_row][big_col][cell_row][cell_col]
big_board = []
for big_row in range(3):
    row_of_mini_boards = []
    for big_col in range(3):
        mini_board = []
        for cell_row in range(3):
            mini_board.append([' ', ' ', ' '])
        row_of_mini_boards.append(mini_board)
    big_board.append(row_of_mini_boards)

# mini_board_winners is a 3x3 grid representing the result of each mini-board
# ' ' means not decided, 'X' if X won, 'O' if O won, 'D' if draw
mini_board_winners = []
for i in range(3):
    mini_board_winners.append([' ', ' ', ' '])

current_player = 'X'
forced_mini_board = None


def coordinates_to_indices(row, col):
    """
    Convert the given absolute row and column (1-9) into the indices for the big board and mini-board cells.

    Parameters:
        row (int): The row number in range 1-9.
        col (int): The column number in range 1-9.

    Returns:
        (int, int, int, int): big_row, big_col, cell_row, cell_col
                              big_row, big_col identify which 3x3 mini-board,
                              cell_row, cell_col identify the cell within that mini-board.
    """
    big_row = (row - 1) // 3
    big_col = (col - 1) // 3
    cell_row = (row - 1) % 3
    cell_col = (col - 1) % 3
    return big_row, big_col, cell_row, cell_col


def get_mini_board_top_left(big_row, big_col):
    """
    Get the top-left corner (x,y) coordinates of the specified mini-board.

    Parameters:
        big_row (int): The big board row index (0-2).
        big_col (int): The big board column index (0-2).

    Returns:
        (float, float): The x and y coordinates of the top-left corner of the mini-board.
    """
    x = ORIGIN_X + big_col*(3*CELL_SIZE)
    y = ORIGIN_Y - big_row*(3*CELL_SIZE)
    return x, y


def get_cell_center(big_row, big_col, cell_row, cell_col):
    """
    Get the center (x,y) coordinates of a specific cell in a mini-board.

    Parameters:
        big_row (int): The big board row index (0-2).
        big_col (int): The big board column index (0-2).
        cell_row (int): The cell row index inside the mini-board (0-2).
        cell_col (int): The cell column index inside the mini-board (0-2).

    Returns:
        (float, float): The x and y coordinates of the cell center.
    """
    top_left_x, top_left_y = get_mini_board_top_left(big_row, big_col)
    cell_x = top_left_x + cell_col*CELL_SIZE + CELL_SIZE/2
    cell_y = top_left_y - cell_row*CELL_SIZE - CELL_SIZE/2
    return cell_x, cell_y


def draw_mark(big_row, big_col, cell_row, cell_col, mark):
    """
    Draw an 'X' or 'O' in the specified cell on the board.

    Parameters:
        big_row, big_col (int): Indices of the mini-board in the big board.
        cell_row, cell_col (int): Indices of the cell inside the mini-board.
        mark (str): 'X' or 'O' to draw.
    """
    x, y = get_cell_center(big_row, big_col, cell_row, cell_col)
    drawer.penup()
    drawer.goto(x, y - 10)
    drawer.color("black")
    drawer.write(mark, align="center", font=('Arial', 24, 'bold'))


def highlight_mini_board(big_row, big_col):
    """
    Draw a red rectangle highlighting the forced mini-board where the player must play.

    Parameters:
        big_row (int): The big board row index of the forced mini-board.
        big_col (int): The big board column index of the forced mini-board.
    """
    top_left_x, top_left_y = get_mini_board_top_left(big_row, big_col)
    drawer.penup()
    drawer.goto(top_left_x, top_left_y)
    drawer.color("red")
    drawer.pensize(3)
    drawer.setheading(0)
    drawer.pendown()
    length = 3*CELL_SIZE
    for i in range(2):
        drawer.forward(length)
        drawer.right(90)
        drawer.forward(length)
        drawer.right(90)
    drawer.color("black")
    drawer.pensize(1)


def draw_labels():
    """
    Draw the row labels (1-9) on the left and column labels (1-9) on the top of the board.
    """
    drawer.penup()
    drawer.color("black")
    drawer.pensize(1)
    # Column labels
    for col in range(1,10):
        x = ORIGIN_X + (col-1)*CELL_SIZE + CELL_SIZE/2
        y = ORIGIN_Y + 20
        drawer.goto(x, y)
        drawer.write(str(col), align="center", font=('Arial',14,'normal'))

    # Row labels
    for row in range(1,10):
        x = ORIGIN_X - 20
        y = ORIGIN_Y - (row-1)*CELL_SIZE - CELL_SIZE/2
        drawer.goto(x, y-5)
        drawer.write(str(row), align="center", font=('Arial',14,'normal'))


def draw_board():
    """
    Clear and redraw the entire board including cells, big board lines, marks, and labels.
    """
    drawer.clear()
    drawer.speed(0)
    drawer.color("black")
    drawer.pensize(1)

    # Draw thin black lines between cells (no perimeter lines)
    for i in range(1,9):
        # Horizontal lines
        line_y = ORIGIN_Y - i*CELL_SIZE
        drawer.penup()
        drawer.goto(ORIGIN_X, line_y)
        drawer.setheading(0)
        drawer.pendown()
        drawer.forward(BOARD_SIZE)

    for i in range(1,9):
        # Vertical lines
        line_x = ORIGIN_X + i*CELL_SIZE
        drawer.penup()
        drawer.goto(line_x, ORIGIN_Y)
        drawer.setheading(-90)
        drawer.pendown()
        drawer.forward(BOARD_SIZE)

    # Draw thicker blue lines to separate 3x3 mini-boards
    drawer.color("blue")
    drawer.pensize(3)

    # Vertical big-board lines
    for big_col_line in [3,6]:
        vx = ORIGIN_X + big_col_line*CELL_SIZE
        drawer.penup()
        drawer.goto(vx, ORIGIN_Y)
        drawer.setheading(-90)
        drawer.pendown()
        drawer.forward(BOARD_SIZE)

    # Horizontal big-board lines
    for big_row_line in [3,6]:
        hy = ORIGIN_Y - big_row_line*CELL_SIZE
        drawer.penup()
        drawer.goto(ORIGIN_X, hy)
        drawer.setheading(0)
        drawer.pendown()
        drawer.forward(BOARD_SIZE)

    # Draw marks (X/O)
    drawer.color("black")
    drawer.pensize(1)
    for big_row in range(3):
        for big_col in range(3):
            for cell_row in range(3):
                for cell_col in range(3):
                    mark = big_board[big_row][big_col][cell_row][cell_col]
                    if mark != ' ':
                        draw_mark(big_row, big_col, cell_row, cell_col, mark)

    # Highlight forced mini-board if any
    if forced_mini_board is not None:
        highlight_mini_board(forced_mini_board[0], forced_mini_board[1])

    # Draw labels
    draw_labels()

    screen.update()


def check_small_board_winner(big_row, big_col):
    """
    Check if a specific mini-board has a winner or is a draw.

    Parameters:
        big_row (int): The big board row of the mini-board.
        big_col (int): The big board column of the mini-board.

    Returns:
        str: 'X' if X won, 'O' if O won, 'D' for draw, or ' ' if still undecided.
    """
    board = big_board[big_row][big_col]
    lines = []

    # rows
    for i in range(3):
        lines.append(board[i][0] + board[i][1] + board[i][2])

    # columns
    for i in range(3):
        lines.append(board[0][i] + board[1][i] + board[2][i])

    # diagonals
    lines.append(board[0][0] + board[1][1] + board[2][2])
    lines.append(board[0][2] + board[1][1] + board[2][0])

    if "XXX" in lines:
        return 'X'
    if "OOO" in lines:
        return 'O'

    # Check if full
    for row_cells in board:
        for cell in row_cells:
            if cell == ' ':
                return ' '
    return 'D'


def update_mini_board_winners():
    """
    Update the mini_board_winners array based on the current state of big_board mini-boards.
    """
    for big_row in range(3):
        for big_col in range(3):
            if mini_board_winners[big_row][big_col] == ' ':
                result = check_small_board_winner(big_row, big_col)
                if result in ['X','O','D']:
                    mini_board_winners[big_row][big_col] = result


def check_big_winner():
    """
    Check if the entire big board (3x3 mini-boards) has a winner or is a draw.

    Returns:
        str: 'X' if X wins the big board, 'O' if O wins the big board, 'D' for draw, or None if still ongoing.
    """
    mb = mini_board_winners
    lines = []

    # Rows of mini-boards
    for i in range(3):
        lines.append(mb[i][0] + mb[i][1] + mb[i][2])
    # Columns of mini-boards
    for i in range(3):
        lines.append(mb[0][i] + mb[1][i] + mb[2][i])
    # Diagonals
    lines.append(mb[0][0] + mb[1][1] + mb[2][2])
    lines.append(mb[0][2] + mb[1][1] + mb[2][0])

    if "XXX" in lines:
        return 'X'
    if "OOO" in lines:
        return 'O'

    # Check if all mini-boards decided
    all_decided = True
    for big_row in range(3):
        for big_col in range(3):
            if mini_board_winners[big_row][big_col] == ' ':
                all_decided = False
                break

    if all_decided:
        return 'D'

    return None


def get_forced_mini_board(last_move):
    """
    Determine which mini-board the next player is forced to play in based on the last move.

    Parameters:
        last_move (tuple): (big_row, big_col, cell_row, cell_col) of the last move.

    Returns:
        (int, int): (big_row, big_col) of the forced mini-board.
    """
    return (last_move[2], last_move[3])


def available_moves(forced_mb):
    """
    Get a list of all available moves given the forced mini-board rules.

    Parameters:
        forced_mb (tuple or None): If not None, it's (big_row, big_col) of the forced mini-board.

    Returns:
        list: A list of tuples (big_row, big_col, cell_row, cell_col) of all possible moves.
    """
    moves = []
    if forced_mb is not None:
        forced_big_row, forced_big_col = forced_mb
        if mini_board_winners[forced_big_row][forced_big_col] == ' ':
            # Must play in this mini-board
            for cell_row in range(3):
                for cell_col in range(3):
                    if big_board[forced_big_row][forced_big_col][cell_row][cell_col] == ' ':
                        moves.append((forced_big_row, forced_big_col, cell_row, cell_col))
            if len(moves) > 0:
                return moves

    # If forced mini-board is decided or no moves there, any open cell is allowed
    for big_row in range(3):
        for big_col in range(3):
            if mini_board_winners[big_row][big_col] == ' ':
                for cell_row in range(3):
                    for cell_col in range(3):
                        if big_board[big_row][big_col][cell_row][cell_col] == ' ':
                            moves.append((big_row,big_col,cell_row,cell_col))
    return moves


def print_board_state():
    """
    Print the current state of the big board in terms of which mini-boards are won or decided.
    """
    print("\nMini-board winners (big board):")
    for big_row in range(3):
        line = []
        for big_col in range(3):
            val = mini_board_winners[big_row][big_col]
            if val == ' ':
                line.append('_')
            else:
                line.append(val)
        print(" ".join(line))
    print("")


def can_place_move(row, col, forced_mb):
    """
    Check if a move is valid based on the forced mini-board and the cell availability.

    Parameters:
        row (int): The absolute row (1-9).
        col (int): The absolute column (1-9).
        forced_mb (tuple or None): The forced mini-board if any.

    Returns:
        (bool, str): (True, "") if valid, (False, "error message") if not valid.
    """
    if not (1 <= row <= 9 and 1 <= col <= 9):
        return False, "Row and column must be between 1 and 9."
    big_row, big_col, cell_row, cell_col = coordinates_to_indices(row, col)
    if big_board[big_row][big_col][cell_row][cell_col] != ' ':
        return False, "That cell is already taken."
    if forced_mb is not None:
        f_br, f_bc = forced_mb
        if mini_board_winners[f_br][f_bc] == ' ':
            if (big_row, big_col) != (f_br, f_bc):
                return False, "You must play in the forced mini-board."
    return True, ""


def play_game():
    """
    Run the main game loop, alternating between players until someone wins or it's a draw.
    """
    global current_player, forced_mini_board
    draw_board()
    last_move = None

    while True:
        update_mini_board_winners()
        big_winner = check_big_winner()
        if big_winner is not None:
            draw_board()
            if big_winner == 'X':
                print("X wins the BIG board!")
            elif big_winner == 'O':
                print("O wins the BIG board!")
            else:
                print("It's a BIG DRAW!")
            break

        # Determine forced mini-board
        if last_move is not None:
            forced_mini_board = get_forced_mini_board(last_move)
        else:
            forced_mini_board = None

        moves = available_moves(forced_mini_board)
        if not moves:
            draw_board()
            print("No moves left, it's a draw!")
            break

        print_board_state()
        draw_board()

        print("Player " + current_player + "'s turn.")
        if forced_mini_board is not None:
            f_br, f_bc = forced_mini_board
            if mini_board_winners[f_br][f_bc] == ' ':
                print("You must play within the mini-board at big-row " + str(f_br+1) + ", big-col " + str(f_bc+1) + ".")
            else:
                print("The forced mini-board is decided/full, you may play in any available cell.")
        else:
            print("You may play in any available cell.")

        print("Enter your move as absolute coordinates (row 1-9, column 1-9):")
        while True:
            try:
                chosen_row = int(input("Row (1-9): "))
                chosen_col = int(input("Column (1-9): "))
                valid, msg = can_place_move(chosen_row, chosen_col, forced_mini_board)
                if valid:
                    big_row, big_col, cell_row, cell_col = coordinates_to_indices(chosen_row, chosen_col)
                    big_board[big_row][big_col][cell_row][cell_col] = current_player
                    last_move = (big_row, big_col, cell_row, cell_col)
                    break
                else:
                    print(msg)
            except ValueError:
                print("Please enter valid numbers.")

        # Switch player
        if current_player == 'X':
            current_player = 'O'
        else:
            current_player = 'X'


def setup_and_start_game():
    """
    Set up and start the game. When the game ends, keep the window open until closed by the user.
    """
    play_game()
    turtle.done()

setup_and_start_game()
