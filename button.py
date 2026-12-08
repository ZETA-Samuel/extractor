import pygame

class Button:

    def __init__(self,x,y,w,h):
        self.x = x
        self.y = y
        self.w = w
        self.h = h
        self.color = 'red'
        self.rect = pygame.Rect(0,0,self.w,self.h)
        self.rect.center = (self.x,self.y)

        # testing area
        self.button_pressed = 0

    def event_handle(self,event):

        mouse_pos = pygame.mouse.get_pos()

        if self.rect.collidepoint(mouse_pos) and event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            self.color = 'green'
            self.button_pressed += 1
            print(f'button pressed:{self.button_pressed}')
        
        else:
            self.color = 'red'
        

    def draw(self,surface):
        pygame.draw.rect(surface,self.color,self.rect)

    
