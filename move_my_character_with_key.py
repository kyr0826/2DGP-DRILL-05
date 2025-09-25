from pico2d import *


width = 800
height = 600

running = True
x = 0
y = 0

open_canvas(width, height)

background = load_image('TUK_GROUND.png')
sheet = load_image('animation_sheet.png')


def draw_scene():
    pass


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