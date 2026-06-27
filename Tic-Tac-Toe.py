from OpenGL.GL import *
import glfw
import numpy as np
import random
from OpenGL.GLUT import *


glutInit()

def check_winner(board):
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] and board[i][0] is not None:
            return board[i][0]
    
    for j in range(3):
        if board[0][j] == board[1][j] == board[2][j] and board[0][j] is not None:
            return board[0][j]

    if board[0][0] == board[1][1] == board[2][2] and board[0][0] is not None:
        return board[0][0]

    if board[0][2] == board[1][1] == board[2][0] and board[0][2] is not None:
        return board[0][2]

def is_board_full(board):
    for row in board:
        for cell in row:
            if cell is None:
                return False
    return True    

#to make the first player random
num = random.randint(0, 1)
computerFirst = False
if num == 1:
    computerFirst = True
    
computeron = True
def computer():
    for i in range(3):
        for j in range(3):
            if board[i][j] is None:
                board[i][j] = 'o'
                if check_winner(board) == 'o':
                    board[i][j] = None
                    return (i, j)
                board[i][j] = None
    
    for i in range(3):
        for j in range(3):
            if board[i][j] is None:
                board[i][j] = 'x'
                if check_winner(board) == 'x':
                    board[i][j] = None
                    return (i, j)
                board[i][j] = None
    
    if board[1][1] is None:
        return (1, 1)
    
    corners = [(0,0), (0,2), (2,0), (2,2)]
    for i, j in corners:
        if board[i][j] is None:
            return (i, j)
    
    for i in range(3):
        for j in range(3):
            if board[i][j] is None:
                return (i, j)
    
    return None

def computer_turn():
    global current_player, game_over, board

    if game_over:
        return

    comp_move = computer()
    if comp_move == None:
        return

    row, col = comp_move
    board[row][col] = current_player

    winner = check_winner(board)
    if winner:
        print(f"{winner} won")
        game_over = True
    elif is_board_full(board):
        print("draw")
        game_over = True

def backGround():

    glColor3f(1.0, 1.0, 1.0) 
    glBegin(GL_LINES)

    glVertex2f(-0.33, -1.0)
    glVertex2f(-0.33, 1.0)
    glVertex2f(0.33, -1.0)
    glVertex2f(0.33, 1.0)

    glVertex2f(-1.0, -0.33)
    glVertex2f(1.0, -0.33)
    glVertex2f(-1.0, 0.33)
    glVertex2f(1.0, 0.33)

    glEnd()

def draw_circle(cx, cy, r = .1, segments=100):
    glBegin(GL_LINE_LOOP)
    for i in range(segments):
        angle = 2 * np.pi * i / segments
        x = cx + r * np.cos(angle)
        y = cy + r * np.sin(angle)
        glVertex2f(x, y)
    glEnd()

def draw_x(xpos, ypos):
    glBegin(GL_LINES)
    size = 0.15
    glVertex2f(xpos - size, ypos - size)
    glVertex2f(xpos + size, ypos + size)
    glVertex2f(xpos + size, ypos - size)
    glVertex2f(xpos - size, ypos + size)

    glEnd()

current_player = 'x'
game_over = False
board = [
    [None, None, None],
    [None, None, None],
    [None, None, None]
]
def change_player():
    global current_player
    if current_player == 'x':
        current_player = 'o'
    else : current_player = 'x'  

def draw_board():
    for i in range(3):
        for j in range(3):
            if board[i][j] == 'x':
                x = (j - 1) * (2/3) 
                y = (1 - i) * (2/3) 
                draw_x(x, y)
            elif board[i][j] == 'o':
                x = (j - 1) * (2/3)
                y = (1 - i) * (2/3)
                draw_circle(x, y)
if computerFirst:
    computer_turn()
    change_player()
def mouse_button_callback(win, button, action, mods):
    global current_player, board, game_over

    if game_over ==True:
        return
    if button == glfw.MOUSE_BUTTON_LEFT and action == glfw.PRESS:
        px, py = glfw.get_cursor_pos(win)

        screen_x = (px / 1000) * 2 - 1  
        screen_y = 1 - (py / 1000) * 2 

        col = -1
        row = -1
        if screen_x < -0.33:
            col = 0
        elif screen_x < 0.33:
            col = 1
        else:
            col = 2
            
        if screen_y > 0.33:
            row = 0
        elif screen_y > -0.33:
            row = 1
        else:
            row = 2

        if board[row][col] is None:

            board[row][col] = current_player

            winner = check_winner(board)
            if winner:
                print(f"{winner} won")
                game_over = True
            elif is_board_full(board):
                print("draw")  
                game_over = True

            change_player()
            
            if not game_over and computeron:
                computer_turn()
                change_player()
            
               

    
def display():
    glClearColor(0.2, 0.3, 0.4, 1.0)
    glClear(GL_COLOR_BUFFER_BIT)             
    backGround()
    draw_board()
    
  #  glFlush()


if not glfw.init():
    raise Exception("GLFW initialization failed")

# إنشاء نافذة
win = glfw.create_window(1000, 1000, "Line Strip Example", None, None)
glfw.make_context_current(win)

glfw.set_mouse_button_callback(win, mouse_button_callback)  

while not glfw.window_should_close(win):
    display()



    

    glfw.swap_buffers(win)
    glfw.poll_events()

glfw.terminate()