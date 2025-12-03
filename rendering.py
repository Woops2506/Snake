import pygame
from constants import *

def draw_background(screen):
	"""Clear screen and draw background"""
	
	screen.fill(COLOR_BLACK)

def draw_separator(screen):
	"""Draw score area separator line"""
	
	separator_rect = pygame.Rect(0, SCORE_AREA_HEIGHT, SCREEN_WIDTH, 2) # 2 pixels tall
	pygame.draw.rect(screen, COLOR_GRAY, separator_rect)

def draw_snake(screen, snake_body):
	"""Draw all snake segments"""
	
	for i, segment_pos in enumerate(snake_body):
		x, y = segment_pos[0], segment_pos[1]

		if i == 0:
			# Head
			head_rect = pygame.Rect(x, y, GRID_SIZE, GRID_SIZE)

			# Rounded corners
			pygame.draw.rect(screen, COLOR_SNAKE_HEAD, head_rect, border_radius=8)

			# Eyes based on direction
			draw_snake_eyes(screen, x, y, snake_body)

			# Highlight
			highlight_rect = pygame.Rect(x + 2, y + 2, GRID_SIZE - 4, GRID_SIZE // 3)
			pygame.draw.rect(screen, COLOR_SNAKE_HIGHLIGHT, highlight_rect, border_radius=4)

		else:
			# Body - alternating colors for pattern
			if i % 2 == 0:
				color = COLOR_SNAKE_BODY
			else:
				color = COLOR_SNAKE_BODY_DARK

			body_rect = pygame.Rect(x, y, GRID_SIZE, GRID_SIZE)

			# Main Body
			pygame.draw.rect(screen, color, body_rect, border_radius=5)

			# Subtle border
			pygame.draw.rect(screen, COLOR_SNAKE_BODY_DARK, body_rect, width=1, border_radius=5)

def draw_snake_eyes(screen, head_x, head_y, snake_body):
	"""Draw eyes on snake head facing movement direction"""

	# Determine direction by comparing to next segment
	if len(snake_body) > 1:
		next_segment = snake_body[1]
		dx = head_x - next_segment[0]
		dy = head_y - next_segment[1]

		if dy < 0: # Moving up (no eyes)
			return

		# Eye position based on direction
		if dx > 0: # Moving right
			eye1_pos = (head_x + 12, head_y + 5)
			eye2_pos = (head_x + 12, head_y + 13)
		
		elif dx < 0: # Moving left
			eye1_pos = (head_x + 6, head_y + 5)
			eye2_pos = (head_x + 6, head_y + 13)

		else: # Moving down
			eye1_pos = (head_x + 5, head_y + 12)
			eye2_pos = (head_x + 13, head_y + 12)

		# Draw eyes
		for eye_pos in [eye1_pos, eye2_pos]:
			pygame.draw.circle(screen, COLOR_WHITE, eye_pos, 3) # White
			pygame.draw.circle(screen, COLOR_BLACK, eye_pos, 1) # Pupil

def draw_food(screen, food, animation_timer):
	"""Draw the food"""
	import math
	
	# Pulsing effect
	pulse = math.sin(animation_timer * 0.005) * 2 # Oscillates between -2 and 2
	size_offset = int(pulse)

	# Main food circle
	food_x = food.x + GRID_SIZE // 2
	food_y = food.y + GRID_SIZE // 2
	radius = (GRID_SIZE // 2) - 2 + size_offset

	# Shadow / Outline
	pygame.draw.circle(screen, COLOR_FOOD_DARK, (food_x + 1, food_y + 1), radius + 1)

	# Main Food
	pygame.draw.circle(screen, COLOR_FOOD, (food_x, food_y), radius)

	# Highlight / Shine
	shine_offset = radius // 3
	pygame.draw.circle(screen, COLOR_FOOD_SHINE, (food_x - shine_offset, food_y - shine_offset), radius // 3)

def draw_score(screen, font, score):
	"""Draw current score in score area"""
	
	text_score = font.render(f"Score: {score}", True, COLOR_WHITE)
	screen.blit(text_score, (20, 35))

def draw_game_over_screen(screen, score, font_large, font_medium, font_small):
	"""Draw game over screen with final score and restart prompt"""
	
	game_over_text = font_large.render(f"GAME OVER!", True, COLOR_RED)
	screen.blit(game_over_text, (150, 200))

	final_score_text = font_medium.render(f"You ate {score} pieces of food!", True, COLOR_WHITE)
	screen.blit(final_score_text, (85, 300))

	instruction_text = font_small.render(f"Press R to Restart or Q for Main Menu", True, COLOR_WHITE)
	screen.blit(instruction_text, (110, 450))

def draw_start_menu(screen, font_large, font_medium, font_small, font_title, selection):
	"""Draw start menu screen"""
	
	title_text = font_title.render("Snake", True, COLOR_GREEN)
	screen.blit(title_text, (185, 50))

	start_text = font_medium.render("Start Game", True, COLOR_WHITE)
	screen.blit(start_text, (200, 250))

	highscore_text = font_medium.render("Highscore        (NYI)", True, COLOR_WHITE)
	screen.blit(highscore_text, (200, 400))

	quit_text = font_medium.render("Quit Game", True, COLOR_WHITE)
	screen.blit(quit_text, (200, 550))

	arrow_text = font_medium.render("->                      <-", True, COLOR_PINK)
	if selection == 1:
		screen.blit(arrow_text, (150, 250))
	
	elif selection == 2:
		screen.blit(arrow_text, (150, 400))

	elif selection == 3:
		screen.blit(arrow_text, (150, 550))

def draw_pause_hint(screen, font_small):
	"""Draw pause instruction"""

	hint_text = font_small.render("Press SPACE to Pause", True, COLOR_BLUE)
	screen.blit(hint_text, (350, 40))

def draw_pause_screen(screen, font):
	"""Draw pause overlay"""
	
	pause_text = font.render("PAUSED", True, COLOR_BLUE)
	screen.blit(pause_text, (200, 300))
	