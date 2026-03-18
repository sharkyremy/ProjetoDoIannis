import pygame #habilita a biblioteca do pygame
import time #habilita a biblioteca do tempo
from random import randint #usa um randomizer

pygame.init()

back = (200, 255, 255) #cor do bg
mw = pygame.display.set_mode((800, 600)) #tamanho do bg
mw.fill(back)
clock = pygame.time.Clock() #tempo

class Area: #quadrados e acho que a hit box
    def __init__(self, x=0, y=0, width=10, height=10, color=None):
        self.rect = pygame.Rect(x, y, width, height)
        self.fill_color = color

    def color(self, new_color):
        self.fill_color = new_color

    def fill(self):
        pygame.draw.rect(mw, self.fill_color, self.rect)

    def outline(self, frame_color, thickness):
        pygame.draw.rect(mw, frame_color, self.rect, thickness)

    def collidepoint(self, x, y):
        return self.rect.collidepoint(x, y) # hitbox

class Label(Area):
    def set_text(self, text, fsize=12, text_color=(0, 0, 0)):
        self.image = pygame.font.SysFont('verdana', fsize).render(text, True, text_color)

    def draw(self, shift_x=0, shift_y=0):
        self.fill()
        mw.blit(self.image, (self.rect.x + shift_x, self.rect.y + shift_y))

RED = (255, 0, 0)
GREEN = (0, 255, 51)
YELLOW = (255, 255, 0)
DARK_BLUE = (0, 0, 100)
BLUE = (80, 80, 255)
LIGHT_GREEN = (200, 255, 200)
LIGHT_RED = (250, 128, 114)

cards = [] # tamanho
num_cards = 4
card_width = 90
card_height = 100
spacing = 20

total_width = num_cards * card_width + (num_cards - 1) * spacing
start_x = (800 - total_width) // 2
start_y = (600 - card_height) // 2

start_time = time.time()
cur_time = start_time

time_text = Label(0, 0, 50, 50, back) #linha 58-72 cor do timer
time_text.set_text('Time:', 40, DARK_BLUE)
time_text.draw(20, 20)

timer = Label(150, 21, 50, 40, back)
timer.set_text('0', 40, DARK_BLUE)
timer.draw(0, 0)

score_text = Label(380, 0, 50, 50, back)
score_text.set_text('Count:', 45, DARK_BLUE)
score_text.draw(20, 20)

score = Label(560, 24, 50, 40, back)
score.set_text('0', 40, DARK_BLUE)
score.draw(0, 0)

for i in range(num_cards):
    new_card = Label(start_x + i * (card_width + spacing), start_y, card_width, card_height, YELLOW)
    new_card.outline(BLUE, 10)
    new_card.set_text('CLICK', 26)
    cards.append(new_card)

wait = 0
points = 0

while True:
    if wait == 0:
        wait = 20
        click = randint(1, num_cards)
        for i in range(num_cards):
            cards[i].color(YELLOW)
            if (i + 1) == click:
                cards[i].draw(10, 40)
            else:
                cards[i].fill()
    else:
        wait -= 1

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            x, y = event.pos
            for i in range(num_cards):
                if cards[i].collidepoint(x, y):
                    if i + 1 == click:
                        cards[i].color(GREEN) #quando acertas o quadrado da linha 96-112
                        points += 1
                    else:
                        cards[i].color(RED)
                        points -= 1
                    cards[i].fill()
                    score.set_text(str(points), 40, DARK_BLUE)
                    score.draw(0, 0)

    elapsed_time = int(time.time() - start_time)
    timer.set_text(str(elapsed_time), 40, DARK_BLUE)
    timer.draw(0, 0)

    new_time = time.time()

    if new_time - start_time >= 11 or points >= 5: #linha 120-123 tela de vitoria ou de derrota
        is_victory = points >= 5 and points > 0
        bg_color = LIGHT_GREEN if is_victory else LIGHT_RED
        message = "You won!!!" if is_victory else "Time is up!!!"

        win = Label(0, 0, 800, 600, bg_color)
        win.fill()

        text_x = 220
        base_y = 180
        line_spacing = 70

        main_message = Label(0, 0, 800, 100, bg_color)
        main_message.set_text(message, 60, DARK_BLUE)
        main_message.draw(text_x, base_y)

        final_score = Label(0, 0, 800, 100, bg_color)
        final_score.set_text(f"Final Score: {points}", 50, DARK_BLUE)
        final_score.draw(text_x, base_y + line_spacing)

        result_time = Label(0, 0, 800, 100, bg_color)
        result_time.set_text(f"Time to complete: {int(new_time - start_time)} sec", 40, DARK_BLUE)
        result_time.draw(text_x-50, base_y + 2 * line_spacing)

        pygame.display.update()

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()

    pygame.display.update()
    clock.tick(50)

    pygame.display.update()

#O Iannis teve aqui ;)
