import pygame
from constants import *

global running
running = True

global lastSpace
global won
won = False
global winningSpaceSize
winningSpaceSize = SPACESIZE

# C:\Users\safyr\AppData\Local\Programs\Python\Python312\python.exe df

class Space:
    '''
    This class represents a single space on the Connect 4 board. It has attributes for its position (x, y), color, and which player owns it (if any). 
    The draw method is responsible for rendering the space on the screen using Pygame.
    The set_owner method updates the ownership and color of the space when a player places a piece there.
    '''

    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.color = WHITE  # Default color is white
        self.owned_by = 0  # No player owns this space initially

    def set_owner(self, player):
        self.owned_by = player
        self.color = PLAYERCOLORS[player]  # Update color based on the player who owns it
        global lastSpace
        lastSpace = self  # Update the global variable to keep track of the last space that was occupied

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (self.x, self.y), 20)

class Column:
    '''
    This class represents a column on the Connect 4 board. It contains a list of Space objects that make up the column. 
    The add_piece method allows a player to place a piece in the column, which updates the ownership and color of the appropriate Space.
    The draw method renders all the spaces in the column on the screen.
    '''

    def __init__(self, x):
        self.x = x
        self.spaces = [Space(x, SPACESIZE + i * SPACESIZE) for i in range(6)]  # Create 6 space items for each column

    def add_piece(self, player):
        for space in reversed(self.spaces):  # Start from the bottom of the column
            if space.owned_by == 0:  # Check if the space is unoccupied
                space.set_owner(player)  # Set ownership and color
                return True  # Piece successfully added
        return False  # Column is full

    def draw(self, screen):
        for space in self.spaces:
            space.draw(screen)

class Board:
    '''
    This class represents the entire Connect 4 board, which consists of multiple Column objects. 
    The draw method renders all the columns and their spaces on the screen.
    The check_win method checks for winning conditions by examining the ownership of spaces in horizontal, vertical, and diagonal directions.
    '''

    def __init__(self):
        self.columns = [Column(SPACESIZE + i * 2*SPACESIZE) for i in range(7)]  # Create 7 columns for the board

    def draw(self, screen):
        for column in self.columns:
            column.draw(screen)

    def check_win(self, player):
        # Check horizontal, vertical, and diagonal for a win condition
        for col in range(7):
            for row in range(6):
                if self.columns[col].spaces[row].owned_by == player:
                    # Check horizontal
                    if col <= 3 and all(self.columns[col + i].spaces[row].owned_by == player for i in range(4)):
                        return True
                    # Check vertical
                    if row <= 2 and all(self.columns[col].spaces[row + i].owned_by == player for i in range(4)):
                        return True
                    # Check diagonal (bottom-left to top-right)
                    if col <= 3 and row >= 3 and all(self.columns[col + i].spaces[row - i].owned_by == player for i in range(4)):
                        return True
                    # Check diagonal (top-left to bottom-right)
                    if col <= 3 and row <= 2 and all(self.columns[col + i].spaces[row + i].owned_by == player for i in range(4)):
                        return True
        return False

def winAnimation(screen, player):
    global winningSpaceSize
    while winningSpaceSize < 900:
        winningSpaceSize += 5
        pygame.draw.circle(screen, PLAYERCOLORS[player], (lastSpace.x, lastSpace.y), winningSpaceSize)
        pygame.display.flip()
        pygame.time.delay(10)
    global running
    running = False
    

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREENWIDTH, SCREENHEIGHT))
    pygame.display.set_caption("Connect 4")
    clock = pygame.time.Clock()

    board = Board()
    current_player = 1  # Start with player 1
    global running
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()  # Get the mouse position
                for column in board.columns:
                    if column.x - 50 < pos[0] < column.x + 50:  # Check if the click is within the column
                        if column.add_piece(current_player):  # Try to add a piece for the current player
                            if board.check_win(current_player):  # Check for a win condition
                                print(f"Player {current_player} wins!")
                                global won
                                won = True
                                winAnimation(screen, current_player)
                            current_player = 2 if current_player == 1 else 1  # Switch players
                        break

        screen.fill(BG)  # Clear the screen
        board.draw(screen)  # Draw the board
        pygame.display.flip()  # Update the display
        clock.tick(60)  # Limit to 60 frames per second

    pygame.quit()

if __name__ == "__main__":
    main()