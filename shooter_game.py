# ¡Crea tu propio juego de disparos!
from pygame import *
from random import * 
from time import time as timer

window = display.set_mode((700, 500))
display.set_caption('Spaceship Game')
background = transform.scale(image.load('galaxy.jpg'), (700, 500))



monsters = sprite.Group()
bullets = sprite.Group()
meteoros = sprite.Group()
lost = 0
lost_1 = 0
win_1 = 0
win_2 = 0
vidas = 3
tiempo = 15
shooooooooot = 0
real_time = True
tiempo_real = True
clock = time.Clock()
FPS = 60

font.init()
font = font.SysFont('Arial', 40)
win = font.render('YOU WIN!', True, (255, 215, 0))
lose = font.render('YOU LOSE!', True, (255, 0, 0))


# clase padre para otros objetos
class GameSprite(sprite.Sprite):
    # constructor de clase
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        # llamamos al constructor de la clase (Sprite):
        sprite.Sprite.__init__(self)

        # cada objeto debe almacenar una propiedad image
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.speed = player_speed

        # cada objeto debe almacenar la propiedad rect en la cual está inscrito
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    # método que dibuja al personaje en la ventana
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


# clase del jugador principal
class Player(GameSprite):
    def update(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_LEFT] and self.rect.x > 5:
            self.rect.x -= 5

        if keys_pressed[K_RIGHT] and self.rect.x < 625:
            self.rect.x += 5
    def shoot(self):
        bullet = Bullet('bullet.png', self.rect.centerx, self.rect.top, 15, 20, -15)
        bullets.add(bullet)
        





class Enemy(GameSprite):
    def update(self):
        n_a_1 = randint(36, 550)
        n_a_2 = randint(1, 3)
        global lost
        self.rect.y += self.speed
        if self.rect.y > 500:
            self.rect.y = -7
            self.rect.x = n_a_1
            self.speed = n_a_2
            lost += 1
    
         

class Bullet(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y <= 0:
            self.kill()


spirit_1 = Player("rocket.png", 35, 410, 70, 95, 4)

for i in range(6):
    n_a_1 = randint(36, 550)
    n_a_2 = randint(1, 3)
    monster = Enemy("ufo.png", n_a_1, 100, 82, 60, n_a_2)
    monsters.add(monster)

for i in range(3):
    n_a_1 = randint(36, 550)
    n_a_2 = randint(1, 3)
    meteoro = Enemy("meteoro.png", n_a_1, 100, 82, 60, n_a_2)
    meteoros.add(meteoro)

game = True
finish_1 = False
tiempo_inicial = timer()
start_time = timer()
while game:
    if finish_1 != True:
        счет = font.render('счет:' + str(lost_1), True, (255, 255, 255))
        пропущено = font.render('пропущено:' + str(lost), True, (255, 255, 255))
        время = font.render('время:' + str(tiempo), True, (255, 255, 255))
        live = font.render(str(vidas), True, (255, 255, 255))
        n_a_1 = randint(36, 550)
        n_a_2 = randint(1.0, 3.0)
        window.blit(background, (0, 0))
        spirit_1.reset()
        spirit_1.update()
        monsters.update()
        monsters.draw(window)
        meteoros.update()
        meteoros.draw(window)
        bullets.update()
        bullets.draw(window)
    for e in event.get():   
        if e.type == QUIT:
            mixer.init()
            mixer.music.load('space.ogg')
            mixer.music.play()
            kick.play()
            game = False
            tiempo_real = True
            tiempo_inicial = timer()
        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
                if shooooooooot < 5 and real_time == True:
                    shooooooooot += 1
                    mixer.init()
                    mixer.music.load('fire.ogg')
                    mixer.music.play()
                    spirit_1.shoot() 
                if shooooooooot >= 5 and real_time == True:
                    start_time = timer()
                    real_time= False

    collides = sprite.groupcollide(monsters, bullets, True, True)

    for c in collides:
        lost_1 += 1
        win_1 += 1
        shooooooooot += 1
        monster = Enemy("ufo.png", n_a_1, 0, 82, 60, n_a_2)
        monsters.add(monster)

    if sprite.spritecollide(spirit_1, meteoros, True):
        vidas += -1
        meteoro = Enemy("meteoro.png", n_a_1, 100, 82, 60, n_a_2)
        meteoros.add(meteoro)
        

    if sprite.spritecollide(spirit_1, monsters, True):
        vidas += -1
        monster = Enemy("ufo.png", n_a_1, 0, 82, 60, n_a_2)
        monsters.add(monster)

    
    if win_1 == 5:
        счет = font.render('счет:' + str(lost_1), True, (255, 255, 255))
        finish_1 = True
        window.blit(win, (265, 225))
    
    if vidas == 0:
        счет = font.render('счет:' + str(lost_1), True, (255, 255, 255))
        live = font.render(str(vidas), True, (255, 255, 255))
        finish_1 = True
        window.blit(lose, (265, 225))
    
    if vidas == 1:
        live = font.render(str(vidas), True, (255, 0, 0))

    if vidas == 2:
        live = font.render(str(vidas), True, (255, 217, 0))

    if vidas == 3:
        live = font.render(str(vidas), True, (149, 255, 0))

    if tiempo == 0:
        время = font.render('время:' + str(tiempo), True, (255, 255, 255))
        finish_1 = True
        window.blit(lose, (265, 225))

    if real_time == False:
        end_time = timer()
        if end_time - start_time >= 3:
            shooooooooot = 0
            real_time = True
        else:
            recharge = font.render('Espera, recargando...', True, (255, 0, 0))
            window.blit(recharge, (220, 430))


    window.blit(счет, (10, 10))
    window.blit(пропущено, (10, 40))
    window.blit(время, (10, 70))
    window.blit(live, (600, 10))
    

    clock.tick(FPS)
    display.update()