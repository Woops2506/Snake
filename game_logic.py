import pygame
import random
from utils import *
from constants import *

def check_game_over(new_head_segment, snake_body):
    """Checks if snake hits wall or itslf.
    Returns true if the snake hits a wall or itself, false otherwise."""
    
    head_x = new_head_segment[0]
    head_y = new_head_segment[1]

    # 1. Wall-Collision Check
    if (head_x < LEFT_BOUNDARY or head_x > RIGHT_BOUNDARY or 
        head_y < TOP_BOUNDARY or head_y > BOTTOM_BOUNDARY):
        return True # Hit a wall (Game over)
    
    # 2. Self-Collision Check
    # Check potential new head position against existing body segments
    for i, segment in enumerate(snake_body):
        if segment[0] == head_x and segment[1] == head_y:
            return True
    return False # Game still running

def check_food_collision(new_head_pos, food, snake_body):
    """Check and handle food collision
    Return true if food was eaten, false otherwise."""
    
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

def movement(game_state):
    """Handle snake movement and game state updates"""
    
    current_time = pygame.time.get_ticks()
    current_speed = calculate_speed(game_state.score)

    # Check if enough time has passed since last move
    if current_time - game_state.last_move_time >= current_speed:
        
        # Check input queue
        if game_state.input_queue:
            game_state.movement_direction = game_state.input_queue.pop(0) # take and apply first item

        # Get current head position
        new_head_x, new_head_y = game_state.snake_body[0]

        # Calculate potential new position based on direction map
        if game_state.movement_direction in DIRECTION_MAP:
            dx, dy = DIRECTION_MAP[game_state.movement_direction]
            new_head_x += dx
            new_head_y += dy
        
        # Define the potential new head segment
        new_head_segment = [new_head_x, new_head_y]

        # 1. Check for game over (wall or self)
        if check_game_over(new_head_segment, game_state.snake_body):
            game_state.game_over = True
            game_state.last_move_time = current_time
            game_state.last_movement_direction = game_state.last_movement_direction
            return

        # 2. Check for food collision
        food_was_eaten = check_food_collision(new_head_segment, game_state.food, game_state.snake_body)
        
        # Increase score if food was eaten
        if food_was_eaten:
            game_state.score += 1

        # Commit the move: Insert the new head segment
        game_state.snake_body.insert(0, new_head_segment)

        # Remove tail
        # If food was NOT eaten, remove the last segment (end of tail)
        if not food_was_eaten:
            game_state.snake_body.pop()

        game_state.last_move_time = current_time
        game_state.last_movement_direction = game_state.movement_direction

def spawn_food(snake_body):
    """Spawn food at random valid location"""

    food_x = random.randint(0, GRID_COLUMNS - 1) * GRID_SIZE
    food_y = random.randint(0, GRID_ROWS - 1) * GRID_SIZE + SCORE_AREA_HEIGHT
    food = pygame.Rect(food_x, food_y, GRID_SIZE, GRID_SIZE)

	# Ensure food is NOT on the snake body
    while [food.x, food.y] in snake_body:
        food_x = random.randint(0, GRID_COLUMNS - 1) * GRID_SIZE
        food_y = random.randint(0, GRID_ROWS - 1) * GRID_SIZE + SCORE_AREA_HEIGHT
    
    return(food)

def handle_input_event(key, game_state):
    """Process user input and handle input queue (less input delay)"""
    
    new_direction = None

    if key == pygame.K_w:
        new_direction = "up"
    elif key == pygame.K_s:
        new_direction = "down"
    elif key == pygame.K_a:
        new_direction = "left"
    elif key == pygame.K_d:
        new_direction = "right"

    if new_direction:
        # Last item in queue (or current direction if queue empty)
        last_dir = game_state.input_queue[-1] if game_state.input_queue else game_state.last_movement_direction
        
        # Check for 180° turn
        opposite = {
            "up": "down",
            "down": "up",
            "left": "right",
            "right": "left"
        }

        if new_direction != opposite.get(last_dir):
            if len(game_state.input_queue) < 2:
                game_state.input_queue.append(new_direction)
                return True
    
    return False
