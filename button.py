import pygame

class Button:

    def __init__(self,x,y,w,h,color,offset=(0,0),image=None,id=None,upgrades=None):
        self.x = x
        self.y = y
        self.w = w
        self.h = h
        self.color = color
        self.base_color = color
        self.rect = pygame.Rect(0,0,self.w,self.h)
        self.rect.center = (self.x,self.y)
        self.image = image
        self.id = id
        self.upgrades = upgrades
        self.increase = 10

        self.offset = offset     # where the target surface sits in the window

        # testing area
        self.button_pressed = 0
        self.press = False
        self.held = False

    def event_handle(self,event):

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            local_pos = (event.pos[0] - self.offset[0], event.pos[1] - self.offset[1])
            if self.rect.collidepoint(local_pos):
                self.press = True
                self.held = True
                self.color = 'green'
                if self.button_pressed >= 1000000:
                    print(f"{self.button_pressed / 1000000}M")
                elif self.button_pressed >= 1000:
                    print(f"{self.button_pressed / 1000}K")
                else:
                    print(f'button pressed:{self.button_pressed}')
                self.buy(self.upgrades,self.id)
                self.upgrade(self.upgrades,self.id)
                
                
        
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            self.held = False
            self.color = self.base_color
            # self.press = False
        

    def draw(self,surface):
        pygame.draw.rect(surface,self.color,self.rect)
        surface.blit(self.image,self.rect)


    def buy(self,upgrades,id):
        if id == 0:
            return
        upgrades[id]['level'] += 1
        upgrades[id]['cost'] *= upgrades[id]['scale'] 
        print(upgrades[id],id)
        print(self.button_pressed)

    def upgrade(self,upgrades,id):
        if id==1:
            if upgrades[id]['cost'] > self.button_pressed:
                print("insufficient funds!!!")
                return
            self.button_pressed -= upgrades[id]['cost']
            self.increase *= upgrades[id]['scale']