import pygame

def format_number(n):
    n = int(n)
    if n >= 1_000_000_000_000:
        return f"{n / 1_000_000_000_000:.2f}T"
    if n >= 1_000_000_000:
        return f"{n / 1_000_000_000:.2f}B"
    if n >= 1_000_000:
        return f"{n / 1_000_000:.2f}M"
    if n >= 1_000:
        return f"{n / 1_000:.1f}K"
    return str(n)

class Button:

    def __init__(self,x,y,w,h,color,offset=(0,0),image=None,id=None,upgrades=None,stats=None):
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
        self.stats = stats
        self.offset = offset     # where the target surface sits in the window

        self.press = False
        self.held = False

    def event_handle(self,event):

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            local_pos = (event.pos[0] - self.offset[0], event.pos[1] - self.offset[1])
            if self.rect.collidepoint(local_pos):
                self.held = True
                self.color = 'green'
                if self.id == 0:
                    self.press = True
                else:
                    self.buy()
            
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            self.held = False
            self.color = self.base_color

    def is_maxed(self):
        # limits used in apply()
        if self.id == 2:
            return self.stats['speed'] >= 13
        if self.id == 3:
            return self.stats['auto_interval'] == 0.5
        return False

    def can_afford(self):
        return self.id != 0  and not self.is_maxed() and self.stats['money'] >= self.upgrades[self.id]['cost']

    def buy(self):
        up = self.upgrades[self.id]

        if self.is_maxed():
            return

        if self.stats['money'] < up['cost']:
            print("insufficient funds!!!")
            return
        self.stats['money'] -= up['cost']
        up['level'] += 1
        up['cost'] = round(up['cost'] * up['cost_scale'])
        self.apply(up)

    def end_screen(self,surface,screen):
        screen.blit(surface,(0,0))

    def apply(self,up):
        if self.id == 1:
            self.stats['per_squeeze'] = round(self.stats['per_squeeze'] * up['effect'])
        elif self.id == 2:
            self.stats['speed'] = min(13,self.stats['speed'] * up['effect'])
        elif self.id == 3:
            self.stats['auto_interval'] = max(0.5, up['effect'] / up['level'])

    def draw(self,surface, font=None):
        pygame.draw.rect(surface,self.color,self.rect)
        if self.image:
            surface.blit(self.image,self.rect)

        if font and self.id:
            up = self.upgrades[self.id]
            affordable = self.can_afford()
            if not affordable:
                shade = pygame.Surface(self.rect.size,pygame.SRCALPHA)
                shade.fill((0,0,0,120))
                surface.blit(shade, self.rect)
            colour = (255,255,255) if affordable else (170,170,170)
            price = "MAX" if self.is_maxed() else f"Cost: {format_number(up['cost'])}"
            info = font.render(f"{up['name']} Lv {up['level']} {price}", True, colour)
            surface.blit(info, info.get_rect(midtop=(self.rect.centerx,self.rect.bottom + 4)))