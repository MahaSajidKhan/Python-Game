import pyttsx3   # Text-to-Speech engine
import pygame
import random
from collections import Counter  # For analyzing player's past moves

# Initialize Pygame
pygame.init()

# Initialize Mixer for Music
pygame.mixer.init()
pygame.mixer.music.load("background_music.wav")  
pygame.mixer.music.set_volume(0.5)  
pygame.mixer.music.play(-1)  # -1 means loop forever


# Initialize Text-to-Speech
tts_engine = pyttsx3.init()   
tts_engine.setProperty('rate', 150)  # Adjust speaking speed
SPEECH_VOLUME = 0.5  # 👈 Global speech volume


# Set Fullscreen Display
info = pygame.display.Info()
WIDTH, HEIGHT = info.current_w, info.current_h   # Get screen resolution
win = pygame.display.set_mode((WIDTH, HEIGHT), pygame.FULLSCREEN)
pygame.display.set_caption("Shadow Self - Adaptive Fighter")

# Fonts
FONT = pygame.font.SysFont("arial", 28)
BIG_FONT = pygame.font.SysFont("arial", 60)

# Colors
WHITE = (255, 255, 255)
RED = (220, 20, 60)
BLUE = (30, 144, 255)
BLACK = (0, 0, 0)
GRAY = (70, 70, 70)

MOVES = ["Punch", "Kick", "Block", "Special"]
COUNTERS = {
    "Punch": "Block",
    "Kick": "Punch",
    "Block": "Special",
    "Special": "Kick"
}

class ShadowAI:
    def __init__(self):
        self.history = []
        self.latest_move = None  # New attribute

    def set_latest_move(self, move):
        self.latest_move = move

    def record(self):
        if self.latest_move is not None:
            self.history.append(self.latest_move)


    def predict(self):
        if not self.history:
           return random.choice(MOVES)
    
    # Focus on last 3 moves instead of all history
        recent = self.history[-3:]
        counts = Counter(recent)
        most_common = counts.most_common(1)[0][0]
    
        predicted = COUNTERS.get(most_common, random.choice(MOVES))
    
    # Add 40% chance to use random move to avoid being predictable
        return predicted if random.random() > 0.4 else random.choice(MOVES)


class Button:
    def __init__(self, x, y, w, h, text):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text

    def draw(self, surface):
    # Colors
        gradient_color_top = (100, 180, 220)
        gradient_color_bottom = (0, 82, 204)  # Darker blue for depth
        border_color = (255, 0, 0)  # Red border


    # Draw gradient background
        for i in range(self.rect.height):
            blend = i / self.rect.height
            r = int(gradient_color_top[0] * (1 - blend) + gradient_color_bottom[0] * blend)
            g = int(gradient_color_top[1] * (1 - blend) + gradient_color_bottom[1] * blend)
            b = int(gradient_color_top[2] * (1 - blend) + gradient_color_bottom[2] * blend)
            pygame.draw.line(surface, (r, g, b), (self.rect.x, self.rect.y + i), (self.rect.x + self.rect.width, self.rect.y + i))

    # Rounded red border
        pygame.draw.rect(surface, border_color, self.rect, 3, border_radius=12)

    # Draw label centered
        label = FONT.render(self.text, True, WHITE)
        label_rect = label.get_rect(center=self.rect.center)
        surface.blit(label, label_rect)


    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)

def draw_fighting_background():
    win.fill((15, 15, 40))
    for i in range(0, WIDTH, 60):
        pygame.draw.line(win, (25, 25, 70), (i, 0), (i, HEIGHT))
    for j in range(0, HEIGHT, 60):
        pygame.draw.line(win, (25, 25, 70), (0, j), (WIDTH, j))
    pygame.draw.circle(win, (50, 50, 100), (WIDTH // 2, HEIGHT // 2), HEIGHT // 3)
    pygame.draw.circle(win, (30, 30, 60), (WIDTH // 2, HEIGHT // 2), HEIGHT // 4)
    pygame.draw.rect(win, (100, 0, 0), (0, HEIGHT - 80, WIDTH, 10))
    pygame.draw.rect(win, (0, 0, 100), (0, 70, WIDTH, 5))

def draw_health_bar(x, y, health, max_health, color):
    ratio = max(0, health / max_health)
    pygame.draw.rect(win, WHITE, (x, y, WIDTH // 6, 25), 2)
    pygame.draw.rect(win, color, (x, y, (WIDTH // 6) * ratio, 25))

def display_text(center, text, font, color=WHITE):
    label = font.render(text, True, color)
    win.blit(label, (center[0] - label.get_width() // 2, center[1]))

def speak_text(text):
      tts_engine.setProperty('volume', SPEECH_VOLUME)
      tts_engine.say(text)
      tts_engine.runAndWait()

   



def draw_move_effect(move, x, y, color):
    if move == "Punch":
        for radius in range(15, 70, 15):
            pygame.draw.circle(win, color, (x, y), radius, 3)
    elif move == "Kick":
        for i in range(5):
            offset = i * 15
            pygame.draw.line(win, color, (x - offset, y + offset), (x + 50 - offset, y + 50 + offset), 4)
    elif move == "Special":
        for i in range(3):
            pygame.draw.circle(win, (255, 255 - i * 80, 0), (x, y), 20 + i * 20, 3)
    elif move == "Block":
        rect_width = 80
        rect_height = 160
        shield_rect = pygame.Rect(x - rect_width // 2, y - rect_height // 2, rect_width, rect_height)
        pygame.draw.rect(win, (150, 200, 255), shield_rect, 5)




def draw_characters():
    global current_player_move, current_ai_move

    # ... draw characters ...
    player_width = 80
    player_height = 160
    ai_width = 80
    ai_height = 160

    pygame.draw.rect(win, BLUE, (WIDTH // 4 - player_width // 2, HEIGHT // 2 - player_height // 2, player_width, player_height))
    pygame.draw.rect(win, RED, (3 * WIDTH // 4 - ai_width // 2, HEIGHT // 2 - ai_height // 2, ai_width, ai_height))
    if current_player_move:
        # use current_player_move instead of player_move
        x, y = WIDTH // 4 + player_width // 2, HEIGHT // 2
        if current_player_move == "Punch":
            pygame.draw.line(win, BLUE, (x, y - 40), (x + 70, y - 70), 6)
            draw_move_effect("Punch", x + 70, y - 70, BLUE)
        elif current_player_move == "Kick":
            pygame.draw.line(win, BLUE, (x, y + 40), (x + 70, y + 70), 6)
            draw_move_effect("Kick", x + 70, y + 70, BLUE)
        elif current_player_move == "Block":
            draw_move_effect("Block", x - player_width // 2, y, BLUE)
        elif current_player_move == "Special":
            pygame.draw.circle(win, BLUE, (x + 30, y), 20)
            draw_move_effect("Special", x + 30, y, BLUE)
    if current_ai_move:
        # use current_ai_move instead of ai_move
        x, y = 3 * WIDTH // 4 - ai_width // 2, HEIGHT // 2
        if current_ai_move == "Punch":
            pygame.draw.line(win, RED, (x, y - 40), (x - 70, y - 70), 6)
            draw_move_effect("Punch", x - 70, y - 70, RED)
        elif current_ai_move == "Kick":
            pygame.draw.line(win, RED, (x, y + 40), (x - 70, y + 70), 6)
            draw_move_effect("Kick", x - 70, y + 70, RED)
        elif current_ai_move == "Block":
            draw_move_effect("Block", x + ai_width // 2, y, RED)
        elif current_ai_move == "Special":
            pygame.draw.circle(win, RED, (x - 30, y), 20)
            draw_move_effect("Special", x - 30, y, RED)









def draw_characters(player_move=None, ai_move=None):
    player_width = 80
    player_height = 160
    ai_width = 80
    ai_height = 160

    pygame.draw.rect(win, BLUE, (WIDTH // 4 - player_width // 2, HEIGHT // 2 - player_height // 2, player_width, player_height))
    pygame.draw.rect(win, RED, (3 * WIDTH // 4 - ai_width // 2, HEIGHT // 2 - ai_height // 2, ai_width, ai_height))

    if player_move:
        x, y = WIDTH // 4 + player_width // 2, HEIGHT // 2
        if player_move == "Punch":
            pygame.draw.line(win, BLUE, (x, y - 40), (x + 70, y - 70), 6)
            draw_move_effect("Punch", x + 70, y - 70, BLUE)
        elif player_move == "Kick":
            pygame.draw.line(win, BLUE, (x, y + 40), (x + 70, y + 70), 6)
            draw_move_effect("Kick", x + 70, y + 70, BLUE)
        elif player_move == "Block":
            draw_move_effect("Block", x - player_width // 2, y, BLUE)
        elif player_move == "Special":
            pygame.draw.circle(win, BLUE, (x + 30, y), 20)
            draw_move_effect("Special", x + 30, y, BLUE)

    if ai_move:
        x, y = 3 * WIDTH // 4 - ai_width // 2, HEIGHT // 2
        if ai_move == "Punch":
            pygame.draw.line(win, RED, (x, y - 40), (x - 70, y - 70), 6)
            draw_move_effect("Punch", x - 70, y - 70, RED)
        elif ai_move == "Kick":
            pygame.draw.line(win, RED, (x, y + 40), (x - 70, y + 70), 6)
            draw_move_effect("Kick", x - 70, y + 70, RED)
        elif ai_move == "Block":
            draw_move_effect("Block", x + ai_width // 2, y, RED)
        elif ai_move == "Special":
            pygame.draw.circle(win, RED, (x - 30, y), 20)
            draw_move_effect("Special", x - 30, y, RED)

def open_settings_menu():
    global SPEECH_VOLUME  # global for modifying speech volume

    clock = pygame.time.Clock()
    dragging_music = False
    dragging_speech = False

    # Current volume levels
    music_volume = pygame.mixer.music.get_volume()
    speech_volume = SPEECH_VOLUME

    # Slider layout
    slider_length = 300
    slider_height = 8
    slider_x = WIDTH // 2 - slider_length // 2
    music_y = HEIGHT // 2 - 80
    speech_y = HEIGHT // 2 + 20

    # Back button BELOW sliders
    back_button_y = HEIGHT // 2 + 120
    back_button = Button(WIDTH // 2 - 60, back_button_y, 120, 50, "Back")

    def draw_slider(label, x, y, value):
        pygame.draw.rect(win, GRAY, (x, y, slider_length, slider_height))
        fill_width = int(slider_length * value)
        pygame.draw.rect(win, BLUE, (x, y, fill_width, slider_height))
        label_surf = FONT.render(f"{label}: {int(value * 100)}%", True, WHITE)
        win.blit(label_surf, (x + slider_length // 2 - label_surf.get_width() // 2, y - 35))

    while True:
        clock.tick(60)
        draw_fighting_background()
        display_text((WIDTH // 2, HEIGHT // 2 - 200), "Settings", BIG_FONT)

        draw_slider("Music Volume", slider_x, music_y, music_volume)
        draw_slider("Speech Volume", slider_x, speech_y, speech_volume)

        back_button.draw(win)  #Draw back button after sliders

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

            elif event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = event.pos
                if back_button.is_clicked((mx, my)):
                    return  # Back to main menu
                if slider_x <= mx <= slider_x + slider_length:
                    if music_y <= my <= music_y + slider_height:
                        dragging_music = True
                    elif speech_y <= my <= speech_y + slider_height:
                        dragging_speech = True

            elif event.type == pygame.MOUSEBUTTONUP:
                dragging_music = dragging_speech = False

            elif event.type == pygame.MOUSEMOTION:
                mx, my = event.pos
                if dragging_music:
                    music_volume = min(1.0, max(0.0, (mx - slider_x) / slider_length))
                    pygame.mixer.music.set_volume(music_volume)
                if dragging_speech:
                    speech_volume = min(1.0, max(0.0, (mx - slider_x) / slider_length))

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return

        # Update global speech volume
        SPEECH_VOLUME = speech_volume



def main_game():

    def round_start_countdown():
        for i in [3, 2, 1, "FIGHT!"]:
            draw_fighting_background()
            text = str(i)
            color = BLUE if isinstance(i, int) else WHITE
            display_text((WIDTH // 2, HEIGHT // 2), text, BIG_FONT, color)
            pygame.display.update()
            speak_text(text)
            pygame.time.wait(700 if isinstance(i, int) else 600)

    clock = pygame.time.Clock()
    ai = ShadowAI()
    buttons = [Button(i * (WIDTH // 4) + 40, HEIGHT - 100, WIDTH // 6, 50, move) for i, move in enumerate(MOVES)]

    total_rounds = 5
    current_round = 1
    round_wins = {"player": 0, "ai": 0}

    while current_round <= total_rounds:
        round_start_countdown()
        player_health = 5
        ai_health = 5
        player_move = None
        ai_move = None
        round_msg = ""
        result_color = WHITE

        while player_health > 0 and ai_health > 0:
            clock.tick(60)
            draw_fighting_background()
            display_text((WIDTH // 2, 100), f"Round {current_round} of {total_rounds}", FONT, WHITE)
            display_text((WIDTH // 2, 140), f"Score - You: {round_wins['player']} | Shadow: {round_wins['ai']}", FONT, WHITE)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    for btn in buttons:
                        if btn.is_clicked(event.pos):
                            player_move = btn.text
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_p: player_move = "Punch"
                    elif event.key == pygame.K_k: player_move = "Kick"
                    elif event.key == pygame.K_b: player_move = "Block"
                    elif event.key == pygame.K_s: player_move = "Special"

            if player_move:
                ai_move = ai.predict()
                ai.set_latest_move(player_move)
                ai.record()


                if player_move == ai_move:
                    round_msg = f"Both used {player_move}. Draw!"
                    result_color = WHITE
                elif COUNTERS[player_move] == ai_move:
                    ai_health -= 1
                    round_msg = f"You used {player_move}, AI used {ai_move}. You hit!"
                    result_color = BLUE
                elif COUNTERS[ai_move] == player_move:
                    player_health -= 1
                    round_msg = f"You used {player_move}, AI used {ai_move}. Shadow hits!"
                    result_color = RED
                else:
                    result = random.choice(["player", "ai", "draw"])
                    if result == "player":
                        ai_health -= 1
                        round_msg = f"Clash! You win this move."
                        result_color = BLUE
                    elif result == "ai":
                        player_health -= 1
                        round_msg = f"Clash! Shadow wins this move."
                        result_color = RED
                    else:
                        round_msg = f"Clash! Draw."
                        result_color = WHITE

                draw_fighting_background()
                draw_health_bar(50, 50, player_health, 5, BLUE)
                display_text((50 + WIDTH // 12, 80), "You", FONT)
                draw_health_bar(WIDTH - WIDTH // 6 - 50, 50, ai_health, 5, RED)
                display_text((WIDTH - WIDTH // 12 - 50, 80), "Shadow", FONT)
                for btn in buttons:
                    btn.draw(win)
                draw_characters(player_move, ai_move)
                display_text((WIDTH // 2, 300), round_msg, FONT, result_color)
                pygame.display.update()
                pygame.time.wait(400)
                player_move = None 
                ai_move = None 
     

            # Draw repeated UI elements
            draw_health_bar(50, 50, player_health, 5, BLUE)
            display_text((50 + WIDTH // 12, 80), "You", FONT)
            draw_health_bar(WIDTH - WIDTH // 6 - 50, 50, ai_health, 5, RED)
            display_text((WIDTH - WIDTH // 12 - 50, 80), "Shadow", FONT)
            for btn in buttons:
                btn.draw(win)
            draw_characters(player_move, ai_move)
            display_text((WIDTH // 2, 300), round_msg, FONT, result_color)
            pygame.display.update()

        # --- Round End ---
        winner = "You" if ai_health <= 0 else "Shadow"
        result_announcement = f"{winner} won Round {current_round}!"
        speak_text(result_announcement)
        display_text((WIDTH // 2, HEIGHT // 2), result_announcement, BIG_FONT, BLUE if winner == "You" else RED)
        pygame.display.update()
        pygame.time.wait(1000)

        if ai_health <= 0:
            round_wins["player"] += 1
        else:
            round_wins["ai"] += 1

        current_round += 1

    # --- Game End ---
    if round_wins["player"] > round_wins["ai"]:
        end_screen(" You Defeated the Shadow!")
    else:
        end_screen(" Shadow Defeated You!")


def end_screen(result_text):
    clock = pygame.time.Clock()
    yes_button = Button(WIDTH // 2 - 110, HEIGHT // 2 + 60, 100, 50, "Yes")
    no_button = Button(WIDTH // 2 + 10, HEIGHT // 2 + 60, 100, 50, "No")
    
        # First show the result screen BEFORE speaking
    clock.tick(60)
    draw_fighting_background()
    display_text((WIDTH // 2, HEIGHT // 2 - 60), result_text, BIG_FONT)
    display_text((WIDTH // 2, HEIGHT // 2), "Do you want to play again?", FONT)
    yes_button.draw(win)
    no_button.draw(win)
    pygame.display.update()

    # Now speak after visuals are shown
    speak_text(result_text)
    speak_text("Do you want to play again?")


    while True:
        clock.tick(60)
        draw_fighting_background()
        display_text((WIDTH // 2, HEIGHT // 2 - 60), result_text, BIG_FONT)
        display_text((WIDTH // 2, HEIGHT // 2), "Do you want to play again?", FONT)
        yes_button.draw(win)
        no_button.draw(win)
        pygame.display.update() 

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if yes_button.is_clicked(event.pos):
                    main_game()
                    return
                elif no_button.is_clicked(event.pos):
                    pygame.quit()
                    return

def game_menu():
    clock = pygame.time.Clock()
    play_button = Button(WIDTH // 2 - 240, HEIGHT // 2, 150, 60, "Play")
    help_button = Button(WIDTH // 2 - 70, HEIGHT // 2, 150, 60, "Help")
    settings_button = Button(WIDTH // 2 + 100, HEIGHT // 2, 150, 60, "Settings")  # 👈 New button

    while True:
        clock.tick(60)
        draw_fighting_background()
        display_text((WIDTH // 2, HEIGHT // 2 - 120), "Shadow Self", BIG_FONT)
        play_button.draw(win)
        help_button.draw(win)
        settings_button.draw(win)  # 👈 Draw it

        pygame.display.update()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if play_button.is_clicked(event.pos):
                    main_game()
                    return
                elif help_button.is_clicked(event.pos):
                    show_help_window()
                elif settings_button.is_clicked(event.pos):  # 👈 Open settings
                    open_settings_menu()


def show_help_window():
    help_win = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()
    running = True
    while running:
        clock.tick(60)
        help_win.fill((20, 20, 50))
        lines = [
            "Welcome to Shadow Self!",
            "",
            "Hello Warrior! Within this arena you'll face the fiercest foe of all-Your Shadow Self.",
            "Your opponent learns from your patterns. Outsmart it!",
            "",
            "Controls:",
            "- Punch: Quick attack, countered by Block.",
            "- Kick: Strong attack (beats Punch, loses to Special)",
            "- Block: Defends, counters Special.",
            "- Special: Powerful move, counters Kick.",
            "",
            "Click 'Play' to begin the battle. Outsmart your shadow!",
            "Click anywhere to return."
        ]
        for i, line in enumerate(lines):
            label = FONT.render(line, True, WHITE)
            help_win.blit(label, (WIDTH // 2 - label.get_width() // 2, 100 + i * 40))
        pygame.display.update()
        for event in pygame.event.get():
            if event.type in (pygame.QUIT, pygame.MOUSEBUTTONDOWN):
                running = False

if __name__ == "__main__":
    if game_menu():
        main_game()
    pygame.quit()
