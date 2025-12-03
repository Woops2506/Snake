import pygame
from game_state import GameState
from constants import *
from game_logic import *
from rendering import *
from utils import *

def main():
	# --- PYGAME SETUP ---
	pygame.init()
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
	pygame.display.set_caption("Snake")
	clock = pygame.time.Clock()

	# --- CREATE GAME STATE OBJECT ---
	game_state = GameState()

	# --- FONTS ---
	font_title = pygame.font.SysFont(FONT_NAME, FONT_SIZE_TITLE, bold=True)
	font_large = pygame.font.SysFont(FONT_NAME, FONT_SIZE_LARGE, bold=True)
	font_medium = pygame.font.SysFont(FONT_NAME, FONT_SIZE_MEDIUM, bold=True)
	font_small = pygame.font.SysFont(FONT_NAME, FONT_SIZE_SMALL)

	# --- MAIN GAME LOOP ---
	running = True
	
	while running:
		# Event polling for user input
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				running = False # Stop the loop when window X is clicked
			
			elif event.type == pygame.KEYDOWN:
				if game_state.status == "playing":
					if event.key == pygame.K_SPACE:
						game_state.status = "paused"
					else:
						handle_input_event(event.key, game_state)

				elif game_state.status == "game_over":
					if event.key == pygame.K_r:
						game_state.reset()
					elif event.key == pygame.K_q:
						game_state.status = "menu"

				elif game_state.status == "paused":
					if event.key == pygame.K_SPACE:
						game_state.status = "playing"

				elif game_state.status == "menu":

					if event.key == pygame.K_w and game_state.selection > 1:
						game_state.selection -= 1
			
					if event.key == pygame.K_s and game_state.selection < 3:
						game_state.selection += 1

					if event.key == pygame.K_SPACE:
						if game_state.selection == 1:
							game_state.reset()
							game_state.status = "playing"
						
						elif game_state.selection == 3:
							running = False

		# --- GAME STATE RENDERING ---
		if game_state.status == "menu":
			draw_background(screen)
			draw_start_menu(screen, font_large, font_medium, font_small, font_title, game_state.selection)
		
		if game_state.status == "playing":
			draw_background(screen)
			draw_separator(screen)
			draw_pause_hint(screen, font_small)
			draw_food(screen, game_state.food, game_state.animation_timer)
			draw_snake(screen, game_state.snake_body)
			draw_score(screen, font_medium, game_state.score)

			# Handle automatic movement
			movement(game_state)

			# Check if game ended
			if game_state.game_over:
				game_state.status = "game_over"

		elif game_state.status == "game_over":
			draw_background(screen)
			draw_game_over_screen(screen, game_state.score, font_large, font_medium, font_small)

		elif game_state.status == "paused":
			draw_background(screen)
			draw_separator(screen)
			draw_food(screen, game_state.food, game_state.animation_timer)
			draw_snake(screen, game_state.snake_body)
			draw_score(screen, font_medium, game_state.score)
			draw_pause_screen(screen, font_large)

		
		# Update display
		pygame.display.flip()
		game_state.animation_timer = pygame.time.get_ticks()
		clock.tick(FPS)

	pygame.quit()

if __name__ == "__main__":
	main()
