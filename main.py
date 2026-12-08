import pygame
import sys

from button import Button

pygame.init()

width,height = 800,600
screen = pygame.display.set_mode((width,height))
pygame.display.set_caption('EXTRACTOR')

# loading assets....
squeezer_sheet_image = pygame.image.load('assets/squeezer.png').convert_alpha()

# connecting files....
button = Button(width/2,500,140,60)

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
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        button.event_handle(event)

    dt = clock.tick(20)

    # update background
    screen.fill('blue')

    # displaying image
    # screen.blit(squeezer_sheet_image,(0,0))

    # animating when the button is pressed
    
    frame = get_image(squeezer_sheet_image,32,48,frame_index * 32)

    if button.press:
        frame_index += 1
        if frame_index == 13:
            frame_index = 0
            button.press = False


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

    button.draw(screen)
    pygame.display.update()

pygame.quit()
sys.exit()