import asyncio
import pygame
import sys
import random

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

# game state
game_state = 'home'

# upgrade plans....
upgrades = {
    0: {"name":"extractor", "level":0, "cost_scale":0,"effect":0, "cost":0},
    1: {"name":"Multiply", "level":0, "cost_scale":1.5,"effect":1.5, "cost": 100},
    2: {"name":"Speed","level":0, "cost_scale":1.2,"effect":1.2, "cost":150},
    3: {"name":"Auto","level":0, "cost_scale":1.15,"effect":3, "cost":250},
}

# stats, shared game state
stats = {
    "money": 0,
    "per_squeeze": 10,
    "speed": 1.0,
    "auto_interval": None,
    "tier": 0,     # which squeezer we are on: 0, 1 or 2
}

# loading assets....
# squeezer_sheet_image = pygame.image.load('assets/squeezer.png').convert_alpha()
increase_button = pygame.image.load('assets/increase_button.png').convert_alpha()
multiply_button = pygame.image.load('assets/multiply_button.png').convert_alpha()
add_button = pygame.image.load('assets/add_button.png').convert_alpha()
coming_soon = pygame.image.load('assets/soon_button.png').convert_alpha()

home = pygame.image.load('assets/home.png').convert_alpha()
background = pygame.image.load('assets/background.png').convert_alpha()
end = pygame.image.load('assets/end.png').convert_alpha()


# connecting files....
button = Button(width/2,height/2,130,200,'red',(0,0),None,0,upgrades,stats)
button_fast = Button(button_window_width/2,50,360,60,(120, 52, 77),(width,0),multiply_button,1,upgrades,stats)
button_production = Button(button_window_width/2,150,360,60,(46,153,106),(width,0),increase_button,2,upgrades,stats)
button_add = Button(button_window_width/2,250,360,60,(186, 133, 152),(width,0),add_button,3,upgrades,stats)
button_coming_soon = Button(button_window_width/2,550,360,60,(186, 133, 152),(width,0),coming_soon,0,upgrades,stats)
upgrade_buttons = [button_fast,button_production,button_add,button_coming_soon]

# fps
clock = pygame.time.Clock()

# text
normal_font = pygame.font.SysFont('Comic Sans MS',28)
text = normal_font.render('Extractor',False,(255,255,255))
text_rect = text.get_rect(center=(width/2,height/2+120))

small_font = pygame.font.SysFont('Comic Sans MS',18)

# floating text shown after each squeeze
popup_font = pygame.font.SysFont('Comic Sans MS',32,bold=True)
popups = [] # each one is [x,y,amount,age]
POPUP_LIFE = 1.0
POPUP_RISE = 80

# extracting image....
def get_image(sheet,width,height,frame_no):
    image = pygame.Surface((width,height), pygame.SRCALPHA)
    image.blit(sheet,(0,0),(frame_no,0,width,height))
    image = pygame.transform.scale(image,(192,192))
    # image.set_colorkey((255,255,255))
    return image

FRAME_COUNT = 13
UPGRADES_PER_SHEET = 5
SHEETS_PER_TIER = 5
MAX_TIER = 3
LEVELS_PER_TIER = UPGRADES_PER_SHEET * SHEETS_PER_TIER

SHEET_FILES = ['squeezer.png','squeezer_2.png','squeezer_3.png','squeezer_4.png','squeezer_5.png','v1_lvl1.png','v1_lvl2.png','v1_lvl3.png','v1_lvl4.png','v1_lvl5.png','v2_lvl1.png','v2_lvl2.png','v2_lvl3.png','v2_lvl4.png','v2_lvl5.png']

# one list of frames for each model
models = []
for file in SHEET_FILES:
    sheet = pygame.image.load(f'assets/{file}').convert_alpha()
    models.append([get_image(sheet, 64,64,i*64) for i in range(FRAME_COUNT)])

frame_index = 0.0
auto_timer = 0.0

# starting costs, used when a new squeezer arrives
base_costs = {key: up['cost'] for key,up in upgrades.items()}

def total_levels():
    return sum(up['level'] for up in upgrades.values())

def next_tier():
    stats['tier'] += 1

    upgrades[1]['level'] = 1

    # Speed and Auto start over
    for key in (2,3):
        upgrades[key]['level'] = 0
        upgrades[key]['cost'] = base_costs[key]
    stats['speed'] = 1.0
    stats['auto_internal'] = None

async def main():
    global game_state, frame_index, auto_timer, popups

    running = True
    while running:
        dt = clock.tick(20)/1000

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                if game_state == 'home':
                    game_state = 'play'
            

            button.event_handle(event)
            for b in upgrade_buttons:
                b.event_handle(event)

        # better squeezer every 25 level
        if total_levels() >= LEVELS_PER_TIER and stats['tier'] < MAX_TIER - 1:

            next_tier()
            auto_timer = 0.0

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
                x = width/2 + random.randint(-60,60)
                popups.append([x,height/2 - 110, stats["per_squeeze"], 0])

        # draw game screen
        if game_state == 'home':
            game_window.blit(home,(0,0))
        elif game_state == 'play':
            screen.fill('blue')
            screen.blit(background,(0,0))
            sheet_in_tier = min(total_levels() // UPGRADES_PER_SHEET,SHEETS_PER_TIER - 1)
            model = stats['tier'] * SHEETS_PER_TIER + sheet_in_tier
            frame = models[model][int(frame_index)]
            screen.blit(frame,frame.get_rect(center=(width/2,height/2)))
            screen.blit(text,text_rect)

            # move,fade and draw popups
            for p in popups:
                p[1] -= POPUP_RISE * dt
                p[3] += dt
                surf = popup_font.render(f"+{format_number(p[2])}", True, (255,230,0))
                surf.set_alpha(max(0,int(255 * (1- p[3] / POPUP_LIFE))))
                screen.blit(surf, surf.get_rect(center=(p[0],p[1])))
            popups = [p for p in popups if p[3] < POPUP_LIFE]

            lines = [
                f"Money: {format_number(stats['money'])}",
                f"Per squeeze: {format_number(stats['per_squeeze'])}",
                f"Speed: x{stats['speed']:.2f}",
                f"Auto: every {stats['auto_interval']:.1f}s" if stats["auto_interval"] else "Auto: off",
            ]

            for i,line in enumerate(lines):
                surf = small_font.render(line, True, (255,255,255))
                screen.blit(surf,(20,20 + i * 26))

            # button.draw(screen)
            button_window.fill((70,70,70))
            for b in upgrade_buttons:
                b.draw(button_window, small_font)

            game_window.blit(screen, (0,0))
            game_window.blit(button_window, (width, 0))

            if stats['tier'] == MAX_TIER - 1 and total_levels() >= LEVELS_PER_TIER:
                button_add.end_screen(end,game_window)

        pygame.display.update()
        await asyncio.sleep(0)

    pygame.quit()
    sys.exit()

asyncio.run(main())