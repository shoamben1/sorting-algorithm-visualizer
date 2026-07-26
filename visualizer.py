import pygame
import random
import math
import os

pygame.init()
pygame.mixer.init()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
finish_sound = pygame.mixer.Sound(os.path.join(BASE_DIR, "success.wav"))


class DrawInformation:
	BLACK = (15, 15, 25)
	WHITE = (255, 255, 255)

	GREEN = (0, 250, 0)
	RED = (255, 0, 0)
	BLUE = (80, 160, 255)
	CYAN = (80 , 220 , 255)
	YELLOW = (255, 220, 80)
	BACKGROUND_COLOR = (15, 15, 20)

	GRADIENTS = [
	(70, 90, 170),
	(90, 120, 210),
	(120, 150, 240)
]

	FONT = pygame.font.SysFont('comicsans', 22)
	SORT_FONT = pygame.font.SysFont('comicsans' , 28)
	LARGE_FONT = pygame.font.SysFont('comicsans', 32)

	SIDE_PAD = 150
	TOP_PAD = 180

	def __init__(self, width, height, lst):
		self.width = width
		self.height = height
		self.color_positions = {}

		#statistics
		self.comparisons = 0
		self.swaps = 0
		self.start_time = None
		self.end_time = None

		self.window = pygame.display.set_mode((width, height))
		pygame.display.set_caption("Sorting Algorithm Visualization")
		self.set_list(lst)

	def set_list(self, lst):
		self.lst = lst
		self.min_val = min(lst)
		self.max_val = max(lst)

		self.block_width = round((self.width - self.SIDE_PAD) / len(lst))
		self.block_height = math.floor((self.height - self.TOP_PAD) / (self.max_val - self.min_val))
		self.start_x = self.SIDE_PAD // 2


def draw(draw_info, algo_name, ascending , speed , color_positions ,finished_message ):
	draw_info.window.fill(draw_info.BACKGROUND_COLOR)

	title = draw_info.LARGE_FONT.render(
		f"{algo_name} - {'Ascending' if ascending else 'Descending'}",
		1,
		draw_info.CYAN
	)

	draw_info.window.blit(
		title,
		(draw_info.width/2 - title.get_width()/2 , 5)
	)

	controls = draw_info.FONT.render(
		"R - Reset | SPACE - Start Sorting | A - Ascending | D - Descending | UP/DOWN Speed",
		1,
		draw_info.WHITE
	)

	speed_text = draw_info.FONT.render(
		f"Speed: {speed}",
		1,
		draw_info.WHITE
	)

	comparisons_text = draw_info.FONT.render(
		f"Comparisons: {draw_info.comparisons}",
		1,
		draw_info.WHITE
	)

	swaps_text = draw_info.FONT.render(
		f"Swaps: {draw_info.swaps}",
		1,
		draw_info.WHITE
	)

	draw_info.window.blit(
		speed_text,
		(20, 110)
	)

	draw_info.window.blit(
		comparisons_text,
		(20, 140)
	)

	draw_info.window.blit(
		swaps_text,
		(20, 170)
	)

	draw_info.window.blit(
		controls,
		(draw_info.width/2 - controls.get_width()/2 , 45)
	)

	sorting = draw_info.FONT.render(
		"I - Insertion Sort | B - Bubble Sort | S - Selection sort | M - Merge sort | Q - Quick sort | H - Heap sort | C - Shaker sort",
		1,
		draw_info.WHITE
	)

	draw_info.window.blit(
		sorting,
		(draw_info.width/2 - sorting.get_width()/2 , 75)
	)

	draw_list(draw_info , color_positions , False)
	
	if finished_message:
		draw_finished_message(draw_info)
	pygame.display.update()

def draw_finished_message(draw_info):

	message = draw_info.LARGE_FONT.render(
		"Sorting Completed Successfully!",
		1,
		draw_info.GREEN
	)

	draw_info.window.blit(
		message,
		(
			draw_info.width / 2 - message.get_width() / 2,
			draw_info.height / 2 - message.get_height() / 2 - 80
		)
	)


def draw_list(draw_info, color_positions=None, clear_bg=False):

	if color_positions is None:
		color_positions = {}

	draw_info.color_positions = color_positions

	lst = draw_info.lst

	if clear_bg:
		clear_rect = (draw_info.SIDE_PAD//2, draw_info.TOP_PAD, 
						draw_info.width - draw_info.SIDE_PAD, draw_info.height - draw_info.TOP_PAD)
		pygame.draw.rect(draw_info.window, draw_info.BACKGROUND_COLOR, clear_rect)

	for i, val in enumerate(lst):
		x = draw_info.start_x + i * draw_info.block_width
		y = min(draw_info.height - (val - draw_info.min_val) * draw_info.block_height, draw_info.height - 10)

		color = draw_info.GRADIENTS[i % 3]

		if i in color_positions:
			color = color_positions[i] 

		pygame.draw.rect(draw_info.window, color, (x, y, draw_info.block_width, draw_info.height))

	if clear_bg:
		pygame.display.update()


def generate_starting_list(n, min_val, max_val):
	lst = []

	for _ in range(n):
		val = random.randint(min_val, max_val)
		lst.append(val)

	return lst

def play_note(value, min_val, max_val):

	frequency = 200 + int(
		(value - min_val) / (max_val - min_val) * 800
	)

	sample_rate = 44100
	duration = 0.05

	samples = []

	for i in range(int(sample_rate * duration)):
		point = int(
			32767 *
			math.sin(2 * math.pi * frequency * i / sample_rate)
		)

		samples.append([point, point])

	sound = pygame.sndarray.make_sound
	sound.play()


def bubble_sort(draw_info, ascending=True):
	lst = draw_info.lst

	for i in range(len(lst) - 1):
		for j in range(len(lst) - 1 - i):
			num1 = lst[j]
			num2 = lst[j + 1]
			draw_info.comparisons += 1

			if (num1 > num2 and ascending) or (num1 < num2 and not ascending):
				draw_info.swaps += 1
				lst[j], lst[j + 1] = lst[j + 1], lst[j]
				draw_list(draw_info, {j: draw_info.GREEN, j + 1: draw_info.RED}, True)
				yield True

	return lst

def insertion_sort(draw_info, ascending=True):
	lst = draw_info.lst

	for i in range(1, len(lst)):
		current = lst[i]

		while True:
			draw_info.comparisons += 1
			ascending_sort = i > 0 and lst[i - 1] > current and ascending
			descending_sort = i > 0 and lst[i - 1] < current and not ascending

			if not ascending_sort and not descending_sort:
				break

			draw_info.swaps += 1
			lst[i] = lst[i - 1]
			i = i - 1
			lst[i] = current
			draw_list(draw_info, {i - 1: draw_info.GREEN, i: draw_info.RED}, True)
			yield True

	return lst

def selection_sort(draw_info, ascending=True):
	lst = draw_info.lst

	for i in range(len(lst)):
		min_index = i

		
		for j in range(i + 1, len(lst)):
			draw_info.comparisons += 1

			if (lst[j] < lst[min_index] and ascending) or \
	   		(lst[j] > lst[min_index] and not ascending):
				min_index = j

		
		if min_index != i:
			draw_info.swaps += 1
			lst[i], lst[min_index] = lst[min_index], lst[i]

			draw_list(
				draw_info,
				{i: draw_info.GREEN, min_index: draw_info.RED},
				True
			)
			yield True

	return lst

def merge(draw_info, start, mid, end, ascending):
	lst = draw_info.lst

	left = lst[start:mid + 1]
	right = lst[mid + 1:end + 1]

	i = 0
	j = 0
	k = start

	while i < len(left) and j < len(right):
		draw_info.comparisons += 1

		if (left[i] <= right[j] and ascending) or (left[i] >= right[j] and not ascending):
			draw_info.swaps += 1
			lst[k] = left[i]
			i += 1
		else:
			draw_info.swaps += 1
			lst[k] = right[j]
			j += 1

		draw_list(
			draw_info,
			{k: draw_info.GREEN},
			True
		)
		yield True

		k += 1

	while i < len(left):
		draw_info.swaps += 1

		lst[k] = left[i]
		i += 1
		k += 1

		draw_list(
			draw_info,
			{k: draw_info.GREEN},
			True
		)
		yield True

	while j < len(right):
		draw_info.swaps += 1

		lst[k] = right[j]
		j += 1
		k += 1

		draw_list(
			draw_info,
			{k: draw_info.GREEN},
			True
		)
		yield True

def merge_sort_recursive(draw_info, start, end, ascending):

	if start >= end:
		return

	mid = (start + end) // 2

	yield from merge_sort_recursive(
		draw_info,
		start,
		mid,
		ascending
	)

	yield from merge_sort_recursive(
		draw_info,
		mid + 1,
		end,
		ascending
	)

	yield from merge(
		draw_info,
		start,
		mid,
		end,
		ascending
	)


def merge_sort(draw_info, ascending=True):

	yield from merge_sort_recursive(
		draw_info,
		0,
		len(draw_info.lst) - 1,
		ascending
	)

	return draw_info.lst

def quick_sort(draw_info, ascending=True):
	lst = draw_info.lst

	yield from quick_sort_recursive(draw_info, 0, len(lst) - 1, ascending)

	return lst


def quick_sort_recursive(draw_info, start, end, ascending):

	if start >= end:
		return

	pivot_index = yield from partition(draw_info, start, end, ascending)

	yield from quick_sort_recursive(
		draw_info,
		start,
		pivot_index - 1,
		ascending
	)

	yield from quick_sort_recursive(
		draw_info,
		pivot_index + 1,
		end,
		ascending
	)


def partition(draw_info, start, end, ascending):

	lst = draw_info.lst

	pivot = lst[end]
	index = start

	for i in range(start, end):
		draw_info.comparisons += 1

		if (lst[i] < pivot and ascending) or (lst[i] > pivot and not ascending):
			draw_info.swaps += 1

			lst[i], lst[index] = lst[index], lst[i]

			draw_list(
				draw_info,
				{i: draw_info.GREEN, index: draw_info.RED},
				True
			)

			yield True

			index += 1

	draw_info.swaps += 1
	lst[index], lst[end] = lst[end], lst[index]

	draw_list(
		draw_info,
		{index: draw_info.GREEN, end: draw_info.RED},
		True
	)

	yield True

	return index

def heapify(draw_info, n, i, ascending):
	lst = draw_info.lst

	largest = i
	left = 2 * i + 1
	right = 2 * i + 2

	if left < n:
		draw_info.comparisons += 1
		if (lst[left] > lst[largest] and ascending) or \
		   (lst[left] < lst[largest] and not ascending):
			largest = left

	if right < n:
		draw_info.comparisons += 1
		if (lst[right] > lst[largest] and ascending) or \
		   (lst[right] < lst[largest] and not ascending):
			largest = right

	if largest != i:
		draw_info.swaps += 1

		lst[i], lst[largest] = lst[largest], lst[i]

		draw_list(
			draw_info,
			{i: draw_info.GREEN, largest: draw_info.RED},
			True
		)
		yield True

		yield from heapify(
			draw_info,
			n,
			largest,
			ascending
		)


def heap_sort(draw_info, ascending=True):

	lst = draw_info.lst
	n = len(lst)

	for i in range(n // 2 - 1, -1, -1):
		yield from heapify(
			draw_info,
			n,
			i,
			ascending
		)

	for i in range(n - 1, 0, -1):
		draw_info.swaps += 1

		lst[i], lst[0] = lst[0], lst[i]

		draw_list(
			draw_info,
			{i: draw_info.GREEN, 0: draw_info.RED},
			True
		)

		yield True

		yield from heapify(
			draw_info,
			i,
			0,
			ascending
		)

	return lst

def shaker_sort(draw_info, ascending=True):
	lst = draw_info.lst

	left = 0
	right = len(lst) - 1

	while left < right:

		for i in range(left, right):

			num1 = lst[i]
			num2 = lst[i + 1]

			draw_info.comparisons += 1

			if (num1 > num2 and ascending) or (num1 < num2 and not ascending):

				draw_info.swaps += 1

				lst[i], lst[i + 1] = lst[i + 1], lst[i]

				draw_list(
					draw_info,
					{i: draw_info.GREEN, i + 1: draw_info.RED},
					True
				)


				yield True

		right -= 1


		for i in range(right, left, -1):

			num1 = lst[i]
			num2 = lst[i - 1]

			if (num1 < num2 and ascending) or (num1 > num2 and not ascending):

				lst[i], lst[i - 1] = lst[i - 1], lst[i]

				draw_list(
					draw_info,
					{i: draw_info.GREEN, i - 1: draw_info.RED},
					True
				)

				yield True

		left += 1

	return lst


			
def main():
	run = True
	clock = pygame.time.Clock()

	n = 50
	min_val = 1
	max_val = 100

	lst = generate_starting_list(n, min_val, max_val)
	draw_info = DrawInformation(1400, 700, lst)
	sorting = False
	ascending = True

	sorting_algorithm = bubble_sort
	sorting_algo_name = "Bubble Sort"
	sorting_algorithm_generator = None

	speed = 10

	finished_message = False

	while run:
		clock.tick(speed)

		if sorting:
			try:
				next(sorting_algorithm_generator)

			except StopIteration:
				sorting = False
				finished_message = True
				finish_sound.play()

				draw_info.color_positions = {}

				draw(
					draw_info,
					sorting_algo_name,
					ascending,
					speed,
					draw_info.color_positions ,
					finished_message
)
		

		draw(draw_info, sorting_algo_name, ascending , speed ,draw_info.color_positions , finished_message)

		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				run = False

			if event.type != pygame.KEYDOWN:
				continue

			if event.key == pygame.K_UP:
				speed += 5

				if speed > 60:
					speed = 60

			elif event.key == pygame.K_DOWN:
				speed -= 5

				if speed < 1:
					speed = 1

			elif event.key == pygame.K_r:
				lst = generate_starting_list(n, min_val, max_val)
				draw_info.set_list(lst)
				sorting = False

			elif event.key == pygame.K_SPACE and sorting == False:
				finished_message = False
				draw_info.comparisons = 0
				draw_info.swaps = 0
				
				sorting = True
				sorting_algorithm_generator = sorting_algorithm(draw_info, ascending)

			elif event.key == pygame.K_a and not sorting:
				ascending = True

			elif event.key == pygame.K_d and not sorting:
				ascending = False

			elif event.key == pygame.K_i and not sorting:
				sorting_algorithm = insertion_sort
				sorting_algo_name = "Insertion Sort"

			elif event.key == pygame.K_b and not sorting:
				sorting_algorithm = bubble_sort
				sorting_algo_name = "Bubble Sort"

			elif event.key == pygame.K_s and not sorting:
				sorting_algorithm = selection_sort
				sorting_algo_name = "Selection Sort"

			elif event.key == pygame.K_m and not sorting:
				sorting_algorithm = merge_sort
				sorting_algo_name = "Merge Sort"

			elif event.key == pygame.K_q and not sorting:
				sorting_algorithm = quick_sort
				sorting_algo_name = "Quick Sort"

			elif event.key == pygame.K_h and not sorting:
				sorting_algorithm = heap_sort
				sorting_algo_name = "Heap Sort"

			elif event.key == pygame.K_c and not sorting:
				sorting_algorithm = shaker_sort
				sorting_algo_name = "Shaker Sort"


	pygame.quit()


if __name__ == "__main__":
	main()