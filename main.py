import pygame
import sys

from button import Button,format_number

pygame.init()

width,height = 800,600
game_width,game_height =  1200,600
game_window = pygame.display.set_mode((game_width,game_height))
pygame.display.set_caption('EXTRACTOR')

# made the screen a section of the actual game window
screen = pygame.Surface((width,height)).convert_alpha()
button_window_width = game_width - width
button_window = pygame.Surface((button_window_width,game_height)).convert_alpha()

# upgrade plans....
upgrades = {
    0: {"name":"extractor", "level":0, "cost_scale":0,"effect":0, "cost":0},
    1: {"name":"Multiply", "level":0, "cost_scale":1.5,"effect":1.5, "cost": 100},
    2: {"name":"Speed","level":0, "cost_scale":1.2,"effect":1.2, "cost":150},
    3: {"name":"Auto","level":0, "cost_scale":1.15,"effect":3, "cost":200},
}

# stats, shared game state
stats = {
    "money": 0,
    "per_squeeze": 10,
    "speed": 1.0,
    "auto_interval": None,
}

# loading assets....
squeezer_sheet_image = pygame.image.load('assets/squeezer.png').convert_alpha()
increase_button = pygame.image.load('assets/increase_button.png').convert_alpha()
multiply_button = pygame.image.load('assets/multiply_button.png').convert_alpha()
add_button = pygame.image.load('assets/add_button.png').convert_alpha()


# connecting files....
button = Button(width/2,height/2,130,200,'red',(0,0),None,0,upgrades,stats)
button_fast = Button(button_window_width/2,50,360,60,(120, 52, 77),(width,0),multiply_button,1,upgrades,stats)
button_production = Button(button_window_width/2,150,360,60,(46,153,106),(width,0),increase_button,2,upgrades,stats)
button_add = Button(button_window_width/2,250,360,60,(186, 133, 152),(width,0),add_button,3,upgrades,stats)
upgrade_buttons = [button_fast,button_production,button_add]

# fps
clock = pygame.time.Clock()

# text
normal_font = pygame.font.SysFont('Comic Sans MS',28)
text = normal_font.render('Extractor',False,(0,0,0))
text_rect = text.get_rect(center=(width/2,height/2+120))

small_font = pygame.font.SysFont('Comic Sans MS',18)

# extracting image....
def get_image(sheet,width,height,frame_no):
    image = pygame.Surface((width,height)).convert_alpha()
    image.blit(sheet,(0,0),(frame_no,0,32,48))
    image = pygame.transform.scale(image,(130,200))
    image.set_colorkey((0,0,0))
    return image

FRAME_COUNT = 13
frames = [get_image(squeezer_sheet_image, 64,64, i * 64) for i in range(FRAME_COUNT)]

frame_index = 0.0
auto_timer = 0.0

running = True
while running:
    dt = clock.tick(20)/1000

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        button.event_handle(event)
        for b in upgrade_buttons:
            b.event_handle(event)

    # auto squeeze
    if stats["auto_interval"] and not button.press:
        auto_timer += dt
        if auto_timer >= stats["auto_interval"]:
            auto_timer = 0
            button.press = True

    # squueezer loop
    if button.press:
        frame_index += stats["speed"]
        if frame_index >= FRAME_COUNT:
            frame_index = 0
            button.press = False
            stats["money"] += stats["per_squeeze"]

    # draw game screen
    screen.fill('blue')
    frame = frames[int(frame_index)]
    screen.blit(frame,frame.get_rect(center=(width/2,height/2)))
    screen.blit(text,text_rect)

    lines = [
        f"Money: {format_number(stats['money'])}",
        f"Per squeeze: {format_number(stats['per_squeeze'])}",
        f"Speed: x{stats['speed']:.2f}",
        f"Auto: every {stats['auto_interval']:.1f}s" if stats["auto_interval"] else "Auto: off",
    ]

    for i,line in enumerate(lines):
        surf = small_font.render(line, True, (0,0,0))
        screen.blit(surf,(20,20 + i * 26))

    # button.draw(screen)
    button_window.fill((70,70,70))
    for b in upgrade_buttons:
        b.draw(button_window, small_font)

    game_window.blit(screen, (0,0))
    game_window.blit(button_window, (width, 0))
    pygame.display.update()

pygame.quit()
sys.exit()