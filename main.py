import pygame
import sys

from button import Button

pygame.init()

width,height = 800,600
screen = pygame.display.set_mode((width,height))
pygame.display.set_caption('EXTRACTOR')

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


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        button.event_handle(event)

    dt = clock.tick(60)

    screen.fill('blue')
    pygame.draw.rect(screen,(255,255,255),extractor_rect,width=5)
    screen.blit(text,text_rect)

    # test area
    # print(dt)

    button.draw(screen)
    pygame.display.update()

pygame.quit()
sys.exit()