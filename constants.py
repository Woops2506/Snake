# Screen & Grid
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 700
SCORE_AREA_HEIGHT = 100 # Top area reserved for score / menu
GRID_SIZE = 20 # Size of snake segment / grid cell (20x20 pixels)
GRID_COLUMNS = SCREEN_WIDTH // GRID_SIZE # Dynamic amount of columns based on screen size
GRID_ROWS = (SCREEN_HEIGHT - SCORE_AREA_HEIGHT) // GRID_SIZE # Dynamic amount of rows based on screen size

# Game Settings
TIME_DELAY = 250 # Time in milliseconds between each snake movement (speed)
FPS = 60

# Boundarys
LEFT_BOUNDARY = 0
RIGHT_BOUNDARY = SCREEN_WIDTH - GRID_SIZE
TOP_BOUNDARY = SCORE_AREA_HEIGHT
BOTTOM_BOUNDARY = SCREEN_HEIGHT - GRID_SIZE

# Colors
COLOR_BLACK = (0, 0, 0)
COLOR_WHITE = (255, 255, 255)
COLOR_GRAY = (128, 128, 128)
COLOR_RED = (255, 0, 0)
COLOR_PINK = (255, 192, 203)
COLOR_GREEN = (0, 255, 0)
COLOR_BLUE = (55, 200, 215)

# Background
COLOR_BACKGROUND = (15, 15, 35)

# Snake with gradient effect
COLOR_SNAKE_HEAD = (100, 255, 100)
COLOR_SNAKE_BODY = (30, 150, 30)
COLOR_SNAKE_BODY_DARK = (0, 100, 0)
COLOR_SNAKE_HIGHLIGHT = (150, 255, 150)
COLOR_SNAKE_DETAIL = (255, 255, 255, 30)

# Food
COLOR_FOOD = (255, 50, 50)
COLOR_FOOD_SHINE = (255, 150, 150)
COLOR_FOOD_DARK = (200, 30, 30)

# UI
COLOR_SEPERATOR = (70, 90, 70)
COLOR_TEXT = (220, 220, 255)
COLOR_TEXT_SHADOW = (50, 50, 70)

# Direction Mapping
DIRECTION_MAP = {
    "up": (0, -GRID_SIZE),
    "down": (0, GRID_SIZE),
    "left": (-GRID_SIZE, 0),
    "right": (GRID_SIZE, 0)
}

# Font settings
FONT_NAME = "arial"
FONT_SIZE_TITLE = 72
FONT_SIZE_LARGE = 48
FONT_SIZE_MEDIUM = 36
FONT_SIZE_SMALL = 24
