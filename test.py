import pygame
import random

# --- GLOBAL GAME CONSTANTS ---

SCREEN_WIDTH = 600
SCREEN_HEIGHT = 700
SCORE_AREA_HEIGHT = 100 # Top area reserved for score / menu
GRID_SIZE = 20 # Size of snake segment / grid cell (20x20 pixels)
TIME_DELAY = 250 # Time in milliseconds between each snake movement (speed)
SCORE_AREA_ROWS = SCORE_AREA_HEIGHT / GRID_SIZE
GRID_COLUMNS = SCREEN_WIDTH // GRID_SIZE # Dynamic amount of columns based on screen size
GRID_ROWS = (SCREEN_HEIGHT - SCORE_AREA_HEIGHT) // GRID_SIZE # Dynamic amount of rows based on screen size

# --- GAME BOUNDARYS ---

LEFT_BOUNDARY = 0
RIGHT_BOUNDARY = SCREEN_WIDTH - GRID_SIZE
TOP_BOUNDARY = SCORE_AREA_HEIGHT
BOTTOM_BOUNDARY = SCREEN_HEIGHT - GRID_SIZE

# Maps direction string to pixel movement (dx, dy)
DIRECTION_MAP = {
    "up": (0, -GRID_SIZE),
    "down": (0, GRID_SIZE),
    "left": (-GRID_SIZE, 0),
    "right": (GRID_SIZE, 0)
}

# --- HELPER FUNCTIONS ---

def check_game_over(new_head_segment, snake_body):
    """
    Checks if the potential new head position results in a game over condition.
    Returns true if the snake hits a wall or itself, false otherwise.
    """
    head_x = new_head_segment[0]
    head_y = new_head_segment[1]

    # 1. Wall-Collision Check
    if (head_x < LEFT_BOUNDARY or head_x > RIGHT_BOUNDARY or 
        head_y < TOP_BOUNDARY or head_y > BOTTOM_BOUNDARY):
        return True # Hit a wall (Game over)
    
    # 2. Self-Collision Check
    # Check potential new head position against existing body segments
    for segment in snake_body:
        if segment[0] == head_x and segment[1] == head_y:
            return True # Hit self (Game over)
        
    return False # Game still running 

def check_food_collision(new_head_pos, food, snake_body):
    """
    Checks for collision between the potential new head position and the food.
    If collision occurs, repositions the food randomly within the playable area.
    Return true if food was eaten, false otherwise.
    """
    # Create a Pygame Rect object for the potential head position
    head_rect = pygame.Rect(new_head_pos[0], new_head_pos[1], GRID_SIZE, GRID_SIZE)
    
    if head_rect.colliderect(food):
        # Flag checking for a position not on the current position of snake segments
        safe_spawn = False
        
        while not safe_spawn:
            # Generate new random food coordinates in playable area
            new_food_x = random.randint(0, GRID_COLUMNS - 1) * GRID_SIZE
            new_food_y = random.randint(0, GRID_ROWS - 1) * GRID_SIZE + SCORE_AREA_HEIGHT

            # Check if the new location collides with the snake body
            if [new_food_x, new_food_y] not in snake_body:
                safe_spawn = True
            
            # Apply the safe coordinates to the food object
            food.x = new_food_x
            food.y = new_food_y
        
        return True
    return False

# --- CORE GAME LOGIC ---

def movement(snake_body, last_move_time, movement_direction, last_movement_direction, food, score):
    """
    Handles snake movement based on time delay, checks for collisions, and updates the snake body.
    Returns (new_move_time, new_direction, is_game_over)
    """
    current_time = pygame.time.get_ticks()

    # Check if enough time has passed since last move
    if current_time - last_move_time >= TIME_DELAY:
        # Get current head position
        new_head_x, new_head_y = snake_body[0]

        # Calculate POTENTIAL new position based on direction map
        if movement_direction in DIRECTION_MAP:
            dx, dy = DIRECTION_MAP[movement_direction]
            new_head_x += dx
            new_head_y += dy
        
        # Define the potential new head segment
        new_head_segment = [new_head_x, new_head_y]

        # 1. Check for game over (wall or self)
        if check_game_over(new_head_segment, snake_body):
            return(current_time, movement_direction, score, True)

        # 2. Check for food collision
        food_was_eaten = check_food_collision(new_head_segment, food, snake_body)
        
        # Increase score if food was eaten
        if food_was_eaten:
            score += 1
        # Commit the move: Insert the new head segment
        snake_body.insert(0, new_head_segment)

        # Remove tail
        # If food was NOT eaten, remove the last segment (end of tail)
        if not food_was_eaten:
            snake_body.pop()
        
        # Move successful: return new time, new direction and game_over = False
        return(current_time, movement_direction, score, False)
    
    # No move occured (time delay not reached): return old state
    return(last_move_time, last_movement_direction, score, False)

def main():
    # --- PYGAME SETUP ---
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()

    # --- GAME STATE VARIABLES ---
    
    running = True       # Main loop control
    game_over = False    # Game over flag
    last_move_time = 0   # Timestamp of the last successful move
    movement_direction = "right"
    last_movement_direction = "right" # Stores the direction the snake is ACTUALLY moving
    font = pygame.font.SysFont("arial", 36, bold=True, italic=True) # Font used for Score display
    score = 0            # Score counter

    # --- INITIAL GAME OBJECTS ---
    
    # Snake starts centered in the playable area (offset adjusted)
    snake_body = [[300, 400], [280, 400], [260, 400]]

    # Initial food placement (random within playable area, offset by score area)
    food_x = random.randint(0, GRID_COLUMNS - 1) * GRID_SIZE
    food_y = random.randint(0, GRID_ROWS - 1) * GRID_SIZE + SCORE_AREA_HEIGHT
    food = pygame.Rect(food_x, food_y, GRID_SIZE, GRID_SIZE)

    # Ensure initial food is NOT on the snake body
    while [food.x, food.y] in snake_body:
        food_x = random.randint(0, GRID_COLUMNS - 1) * GRID_SIZE
        food_y = random.randint(0, GRID_ROWS - 1) * GRID_SIZE + SCORE_AREA_HEIGHT
    
    #--- MAIN GAME LOOP ---
    
    while running:
    # Event polling for user input
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False # Stop the loop when window X is clicked

        # Clear the screen
        screen.fill("black")

        # Draw the score area seperator line
        separator_rect = pygame.Rect(0, SCORE_AREA_HEIGHT, screen.get_width(), 2) # 2 pixels tall
        pygame.draw.rect(screen, "gray", separator_rect)

        # Draw the food
        pygame.draw.rect(screen, "red", food)

        # Draw the snake body segments
        for segment_pos in snake_body:
             # segment_pos is [x, y]
             segment_rect = segment_pos[0], segment_pos[1], GRID_SIZE, GRID_SIZE
             pygame.draw.rect(screen, "pink", segment_rect)

        # --- INPUT HANDLING (preventing 180-degree turns) ---
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            if last_movement_direction != "down":
                movement_direction = "up"
        if keys[pygame.K_s]:
            if last_movement_direction != "up":
                movement_direction = "down"
        if keys[pygame.K_a]:
            if last_movement_direction != "right":
                movement_direction = "left"
        if keys[pygame.K_d]:
            if last_movement_direction != "left":
                movement_direction = "right"
        
        # --- MOVEMENT UPDATE ---
        # The movement function returns the updated state variables
        last_move_time, last_movement_direction, score, game_over = movement(snake_body,
                                    last_move_time, movement_direction, last_movement_direction, food, score)

        # Project score in the score area
        text_surface = font.render(f"Score: {score}", True, "white")
        screen.blit(text_surface, (20, 35))

        # Check the game_over flag returned by the movement function
        if game_over:
            running = False # Quit the loop
        
        # Update entire screen display
        pygame.display.flip()

        # Limit frame rate to 60 FPS
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()