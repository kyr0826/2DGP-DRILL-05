from pico2d import *

width = 800
height = 600

TUK_WIDTH = 1280
TUK_HEIGHT = 720

running = True
x = TUK_WIDTH//2
y = TUK_HEIGHT//2
lastDirX = 0
dirX = 0
dirY = 0
frame = 0
elapsed = 0
open_canvas(TUK_WIDTH, TUK_HEIGHT)

background = load_image('TUK_GROUND.png')
sheet = load_image('animation_sheet.png')

def draw_character():
    global dirX, dirY, frame, elapsed

    animIndex = 0
    isMoving = dirX != 0 or dirY != 0

    if not isMoving and lastDirX != 0:
        animIndex = 0 if lastDirX > 0 else 1

    if isMoving:
        if dirX != 0:
            animIndex = 2 if dirX > 0 else 3
        else:
            animIndex = 2 if lastDirX >= 0 else 3

    sheet.clip_draw(1 + 100*frame, 1 + 100*(3-animIndex),100, 100, x, y)
    elapsed += 0.01
    if elapsed >= 4/60:
        frame = (frame+1)%8
        elapsed = 0
    pass

def draw_scene():
    clear_canvas()
    background.draw(TUK_WIDTH//2,TUK_HEIGHT//2)
    draw_character()
    update_canvas()
    delay(0.01)


def handle_events():
    global running, dirX, dirY, lastDirX

    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN:
            if event.key == SDLK_ESCAPE:
                running = False
            elif event.key == SDLK_RIGHT:
                dirX += 1
            elif event.key == SDLK_LEFT:
                dirX -= 1
            elif event.key == SDLK_UP:
                dirY -= 1
            elif event.key == SDLK_DOWN:
                dirY += 1
        elif event.type == SDL_KEYUP:
            if event.key == SDLK_RIGHT:
                if dirX - 1 == 0:
                    lastDirX = dirX
                dirX -= 1
            elif event.key == SDLK_LEFT:
                if dirX + 1 == 0:
                    lastDirX = dirX
                dirX += 1
            elif event.key == SDLK_UP:
                dirY += 1
            elif event.key == SDLK_DOWN:
                dirY -= 1
    pass

def update_pos():
    global x, y, dirX, dirY
    global TUK_WIDTH, TUK_HEIGHT
    x += dirX * 5
    if x > TUK_WIDTH - 20:
        x = TUK_WIDTH - 20
    if x < 20:
        x = 20

    y -= dirY * 5
    if y > TUK_HEIGHT - 30:
        y = TUK_HEIGHT - 30
    if y < 30:
        y = 30
    pass


while running:
    draw_scene()
    handle_events()
    update_pos()
    pass

close_canvas()