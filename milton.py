import pygame
from pygame.locals import *
import sys
import textwrap

SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
SCREEN_SIZE = (SCREEN_WIDTH, SCREEN_HEIGHT)
CAPTION = "Milton"

# Colors
BLACK = (0, 0, 0)
WHITE = (200, 200, 200)
GREEN = (0, 255, 0) # Classic terminal green

# Text parameters
FONT_SIZE = 18
PROMPT = "> "
MAX_LINES_TO_DISPLAY = 30 # A reasonable limit for the screen height
LINE_HEIGHT = FONT_SIZE + 4
PADDING = 10
TEXT_AREA_WIDTH = SCREEN_WIDTH - 2 * PADDING

pygame.init()

screen = pygame.display.set_mode(SCREEN_SIZE)
pygame.display.set_caption(CAPTION)

clock = pygame.time.Clock()
# Note: 'Fish.png' must be in the same directory for this to load
Milton = pygame.image.load('Fish.png').convert() 
font = pygame.font.SysFont('Arial', FONT_SIZE)
text_surface = font.render('Hello Pygame!', True, (255, 255, 255))
game_log = []
current_input = ""

def wrap_text(text):
    """Wraps text based on the screen width and font size."""
    # Estimate the maximum number of characters that fit on one line
    char_width = font.size('M')[0]
    max_chars_per_line = TEXT_AREA_WIDTH // char_width
    return textwrap.wrap(text, width=max_chars_per_line)

def add_to_log(text):
    """Adds text to the game log, handling line wrapping."""
    lines = wrap_text(text)
    game_log.extend(lines)

def draw_text():
    """Renders the game log and the current input on the screen."""
    screen.fill(BLACK)
    
    # Calculate the vertical space needed for the output text area
    output_area_height = SCREEN_HEIGHT - LINE_HEIGHT - PADDING * 2
    max_visible_lines = output_area_height // LINE_HEIGHT
    
    # Determine the start index for rendering the log
    num_log_lines = len(game_log)
    start_index = max(0, num_log_lines - max_visible_lines)
    
    y_offset = PADDING

    # 1. Draw Game Log (Output)
    for i in range(start_index, num_log_lines):
        line = game_log[i]
        text_surface = font.render(line, True, WHITE)
        screen.blit(text_surface, (PADDING, y_offset))
        y_offset += LINE_HEIGHT

    # 2. Draw Separator Line
    pygame.draw.line(screen, GREEN, (0, y_offset), (SCREEN_WIDTH, y_offset), 2)
    y_offset += PADDING

    # 3. Draw Input Prompt
    input_text = f"{PROMPT}{current_input}"
    input_surface = font.render(input_text, True, GREEN)
    screen.blit(input_surface, (PADDING, y_offset))
    screen.blit(Milton, (320, 240))
    pygame.display.flip()

# Initialize log with a welcome message
add_to_log("Welcome to Milton's text-based adventure.")
add_to_log("Type 'help' for a list of commands.")
add_to_log("")

while True:
    # Process player inputs.
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
        
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                if current_input:
                    # Execute the command and get a response
                    add_to_log(f"{PROMPT}{current_input}")
                    
                    # Placeholder for command execution logic
                    if current_input.lower() == "help":
                        add_to_log("Available commands: help, look, quit.")
                    elif current_input.lower() == "quit":
                        pygame.quit()
                        raise SystemExit
                    else:
                        add_to_log(f"Unknown command: '{current_input}'.")

                    current_input = "" # Clear input after execution
                else:
                    # If user just hits enter, just add the prompt to the log
                    add_to_log(PROMPT)
            
            elif event.key == pygame.K_BACKSPACE:
                # Remove the last character
                current_input = current_input[:-1]
            
            elif event.unicode and len(current_input) < 100: # Limit input length
                # Only allow standard characters, not control keys or meta keys
                # This logic is a simple attempt; for robust input, see text input libraries
                if event.key not in (pygame.K_LSHIFT, pygame.K_RSHIFT, pygame.K_LCTRL, pygame.K_RCTRL, pygame.K_LALT, pygame.K_RALT):
                    current_input += event.unicode
    
    # Do logical updates here.
    # ...

    # Render the graphics here.
    draw_text()  # Refresh on-screen display
    
    # screen.blit(Milton, (320, 240)) # Keep outside draw_text if it's not part of the terminal UI
    # screen.blit(text_surface, (90, 50))

    clock.tick(60) # wait until next frame
