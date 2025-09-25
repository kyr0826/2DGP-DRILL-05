from pico2d import *


width = 800
height = 600

TUK_WIDTH = 1280
TUK_HEIGHT = 720

running = True
x = TUK_WIDTH//2
y = TUK_HEIGHT//2
dirX = 0
dirY = 0

open_canvas(TUK_WIDTH, TUK_HEIGHT)

background = load_image('TUK_GROUND.png')
sheet = load_image('animation_sheet.png')

def draw_character():
    pass


def draw_scene():
    clear_canvas()
    background.draw(TUK_WIDTH//2,TUK_HEIGHT//2)
    draw_character()
    update_canvas()
    delay(0.01)


def handle_events():
    pass

def update_pos():
    pass


while running:
    draw_scene()
    handle_events()
    update_pos()
    pass

close_canvas()