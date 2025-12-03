import pygame
import random
from constants import *

class GameState:
	"""Managing and manipulating all game state variables"""

	def __init__(self):
		# Snake data
		self.snake_body = [[300, 400], [280, 400], [260, 400]]
		self.movement_direction = "right"
		self.last_movement_direction = "right"

		# Game state flags
		self.game_over = False
		self.paused = False
		self.status = "menu" # "menu", "playing", "game_over", "paused"

		# Menu selection
		self.selection = 1

		# Scoring
		self.score = 0
		self.high_score = 0 #NYI

		# Input Queue
		self.input_queue = []

		# Timing
		self.last_move_time = 0

		# Game objects
		from game_logic import spawn_food
		self.food = spawn_food(self.snake_body)

		# Animation timing
		self.animation_timer = 0

	def reset(self):
		"""Reset game state to initial values"""
		
		self.__init__()
		self.status = "playing"
