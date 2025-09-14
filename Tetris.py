import pygame
import random

scr = pygame.display.set_mode((400, 800))
clock = pygame.time.Clock()

"""
cube size = 40
w = 40x10 = 400
h = 40x20 = 800
"""

"""
important stuff:

moving a peice to the side into a block causes it to land, it shouldnt unless it hits the top
so add side collision

fix sides collisions
should be easy

sometimes floor gliches
I HATE COLISION!!!!!

add rotation
i thought i had escaped rotation matrixes
when i stopped making my 3d renderer sigh

changed creating of the peices to prepare for roating
row 1-3 comes collum 1-3 vice versa then redefine the peice, easy rotation
"""

lastrand = 99
def tetris_random():
    global lastrand
    while True:
        temp = random.randint(1, 6)
        if temp != lastrand:
            lastrand = temp
            return temp
    

startingPos = 200
basespeed = 60
speed = basespeed


tetris_peice = [
    ["0", "0", "0"],
    ["0", "0", "0"],
    ["0", "0", "0"]
    ]

current_piece = []
def create_piece(type=0):
    global tetris_peice
    
    current_piece.clear()

    if type == 1: #t piece
        tetris_peice = [
            ["0", "0", "0"],
            ["1", "1", "1"],
            ["0", "1", "0"]
            ]
        
    if type == 2: #l peice
        tetris_peice = [
            ["0", "1", "0"],
            ["0", "1", "0"],
            ["0", "1", "1"]
            ]

    if type == 3: #rl peice
        tetris_peice = [
            ["0", "1", "0"],
            ["0", "1", "0"],
            ["1", "1", "0"]
            ]

    if type == 4: #square peice
        tetris_peice = [
            ["0", "0", "0"],
            ["1", "1", "0"],
            ["1", "1", "0"]
            ]

    if type == 5: #s peice
        tetris_peice = [
            ["0", "0", "0"],
            ["1", "1", "0"],
            ["0", "1", "1"]
            ]

    if type == 6: #z peice
        tetris_peice = [
            ["0", "0", "0"],
            ["0", "1", "1"],
            ["1", "1", "0"],
            ]


    for i in range(3):
        for ii in range(3):
            if tetris_peice[i][ii] == "1":
                current_piece.append(pygame.Rect((0+40*ii, 0+40*i), (40, 40)))
    
    
    
piececast = pygame.Rect((0, 0), (40, 40))
create_piece(tetris_random())

landed_pieces = [pygame.Rect((9990, -40), (0, 0))]
frame = 0

def can_move_sideways(dx):
    for block in current_piece:
        piececast.x = block.x + dx
        piececast.y = block.y
        if piececast.x < 0 or piececast.x >= 400:
            return False
        for landed in landed_pieces:
            if piececast.colliderect(landed):
                return False
    return True

def rotate_peice():
    global current_piece, tetris_peice

    # Rotate the 3x3 matrix
    tetris_peice = [
        [tetris_peice[2][0], tetris_peice[1][0], tetris_peice[0][0]],
        [tetris_peice[2][1], tetris_peice[1][1], tetris_peice[0][1]],
        [tetris_peice[2][2], tetris_peice[1][2], tetris_peice[0][2]]
    ]

    # Find center of piece in pixels (average block position)
    sum_x = sum(block.x for block in current_piece)
    sum_y = sum(block.y for block in current_piece)
    avg_x = sum_x / len(current_piece)
    avg_y = sum_y / len(current_piece)

    # Snap center to nearest 40x40 grid position
    center_x = round(avg_x / 40) * 40
    center_y = round(avg_y / 40) * 40

    # Rebuild rotated piece around center
    current_piece.clear()
    for i in range(3):
        for j in range(3):
            if tetris_peice[i][j] == "1":
                offset_x = (j - 1) * 40
                offset_y = (i - 1) * 40
                new_x = center_x + offset_x
                new_y = center_y + offset_y
                current_piece.append(pygame.Rect((new_x, new_y), (40, 40)))



# starts the mainloop
pygame.init()
run = True
while run:

    key = pygame.key.get_pressed()
    if frame % 15 == 1:
        if key[pygame.K_a] and can_move_sideways(-40):
            for block in current_piece:
                block.x -= 40
        if key[pygame.K_d] and can_move_sideways(40):
            for block in current_piece:
                block.x += 40
        if key[pygame.K_w]:
            rotate_peice()

                    

    if key[pygame.K_s] == True:
        speed = basespeed / 3
    else:
        speed = basespeed
        
    # collision detection
    for i in range(len(current_piece)):

        # checks if piece touches floor
        if current_piece[i].y == 760:

            # adds to placed peices list
            for i in range(len(current_piece)):
                landed_pieces.append(current_piece[i])

            # creates a new peice
            create_piece(tetris_random())
            break

    landed = False
    for i in range(len(current_piece)):
        piececast.x = current_piece[i].x
        piececast.y = current_piece[i].y + 40  # simulate falling one block

        for landed_piece in landed_pieces:
            if piececast.colliderect(landed_piece):
                landed = True
                break

    if landed:
        for block in current_piece:
            landed_pieces.append(block)
        create_piece(tetris_random())

    # draw stack
    scr.fill((255, 255, 255))

    # draws pieces
    for i in range(len(current_piece)):
        pygame.draw.rect(scr, (0, 0, 0), current_piece[i])

    # draws landed peices
    for i in range(len(landed_pieces)):
        pygame.draw.rect(scr, (0, 0, 0), landed_pieces[i])

    pygame.display.flip()

    # moves the piece down
    if frame % speed == 1:
        for i in range(len(current_piece)):
            current_piece[i].y += 40

    # event handler 
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False  

    # frame counter
    if frame != 120:
        frame += 1
    else:
        frame = 0

    clock.tick(120)
    
pygame.quit()
