import pygame
import sys

from button import Button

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
    0: {"name":"extractor", "level":0, "scale":0, "cost":0},
    1: {"name":"Multiply", "level":0, "scale":1.5, "cost": 100},
    2: {"name":"Speed","level":0, "scale":1.2, "cost":150},
    3: {"name":"Auto","level":0, "scale":1.15, "cost":200},
}

# loading assets....
squeezer_sheet_image = pygame.image.load('assets/squeezer.png').convert_alpha()
increase_button = pygame.image.load('assets/increase_button.png').convert_alpha()
multiply_button = pygame.image.load('assets/multiply_button.png').convert_alpha()
add_button = pygame.image.load('assets/add_button.png').convert_alpha()


# connecting files....
button = Button(width/2,height/2,130,200,'red',(0,0),None,0,upgrades)
button_fast = Button(button_window_width/2,50,360,60,(120, 52, 77),(width,0),multiply_button,1,upgrades)
button_production = Button(button_window_width/2,130,360,60,(46,153,106),(width,0),increase_button,2,upgrades)
button_add = Button(button_window_width/2,210,360,60,(186, 133, 152),(width,0),add_button,3,upgrades)

# fps
clock = pygame.time.Clock()

# Extractor Rect
extractor_rect = pygame.Rect(0,0,130,200)
extractor_rect.center=(width/2,height/2)

# text
normal_font = pygame.font.SysFont('Comic Sans MS',28)
text = normal_font.render('Extractor',False,(0,0,0))
text_rect = text.get_rect(center=(width/2,height/2+120))

small_font = pygame.font.SysFont('Comic Sans MS',18)



frame_index = 0

# extracting image....
def get_image(sheet,width,height,frame_no):
    image = pygame.Surface((width,height)).convert_alpha()

    image.blit(sheet,(0,0),(frame_no,0,32,48))
    image = pygame.transform.scale(image,(130,200))
    image.set_colorkey((0,0,0))

    return image

frame = get_image(squeezer_sheet_image,32,48,0)

running = True
while running:
    button_window.fill((70,70,70))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        button.event_handle(event)
        button_fast.event_handle(event)
        button_production.event_handle(event)
        button_add.event_handle(event)

    dt = clock.tick(20)

    # update background

    screen.fill('blue')
    
    frame = get_image(squeezer_sheet_image,32,48,frame_index * 32)

    # squueezer loop
    if button.press:
        frame_index += 1
        if frame_index == 13:
            frame_index = 0
            button.press = False
            button.button_pressed += button.increase


    # selecting frame

    frame_rect = frame.get_rect(center=(width/2,height/2))


    # show frame image
    screen.blit(frame,frame_rect)

    # pygame.draw.rect(screen,(255,255,255),extractor_rect,width=5)
    screen.blit(text,text_rect)

    # test area
    # print(dt)
    counter = small_font.render(f'Counter:{button.button_pressed}',False,(0,0,0))
    counter_rect = counter.get_rect(center=(100,50))
    screen.blit(counter,counter_rect)


    # button.draw(screen)
    button_fast.draw(button_window)
    button_production.draw(button_window)
    button_add.draw(button_window)
    game_window.blit(screen,(0,0))
    game_window.blit(button_window,(width,0))
    pygame.display.update()

pygame.quit()
sys.exit()