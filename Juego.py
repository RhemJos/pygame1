from pygame import *


#clase padre para otros sprites
class GameSprite(sprite.Sprite):
 #constructor de clase
 def __init__(self, player_image, player_x, player_y, size_x, size_y):
     # Llamada al constructor de la clase (Sprite):
     sprite.Sprite.__init__(self)
     # cada sprite debe almacenar la propiedad de imagen
     self.image = transform.scale(image.load(player_image), (size_x, size_y))


     # cada sprite debe almacenar la propiedad rect - el rectángulo en donde está dibujado
     self.rect = self.image.get_rect()
     self.rect.x = player_x
     self.rect.y = player_y
 # el método que dibuja al personaje en la ventana
 def reset(self):
     window.blit(self.image, (self.rect.x, self.rect.y))


# clase del jugador principal
class Player(GameSprite):
 # el método en el cual el sprite es controlado por las teclas de flechas del teclado
 def __init__(self, player_image, player_x, player_y, size_x, size_y, player_x_speed,player_y_speed):
     # Llamada al constructor de la clase (Sprite):
     GameSprite.__init__(self, player_image, player_x, player_y,size_x, size_y)


     self.x_speed = player_x_speed
     self.y_speed = player_y_speed


 def update(self):
      ''' mueve al personaje aplicando la velocidad actual en las direcciones horizontal y vertical'''
      # primero el movimiento horizontal
      if packman.rect.x <= win_width-80 and packman.x_speed > 0 or packman.rect.x >= 0 and packman.x_speed < 0:
        self.rect.x += self.x_speed
      # si vamos detrás de una pared, nos pararemos frente a él
      platforms_touched = sprite.spritecollide(self, barriers, False)
      if self.x_speed > 0: # vamos a la derecha, el borde derecho del personaje aparece frente al borde izquierdo de la pared
          for p in platforms_touched:
              self.rect.right = min(self.rect.right, p.rect.left) # si se tocaron varias paredes al mismo tiempo, entonces el borde derecho es el mínimo posible
      elif self.x_speed < 0: # vamos a la izquierda, entonces colocamos el borde izquierdo del personaje frente al borde derecho de la pared
          for p in platforms_touched:
              self.rect.left = max(self.rect.left, p.rect.right) # si se tocaron varias paredes, entonces el borde izquierdo es el máximo
      if packman.rect.y <= win_height-80 and packman.y_speed > 0 or packman.rect.y >= 0 and packman.y_speed < 0:
        self.rect.y += self.y_speed
      # si vamos detrás de una pared, nos pararemos frente a él
      platforms_touched = sprite.spritecollide(self, barriers, False)
      if self.y_speed > 0: # yendo hacia abajo
          for p in platforms_touched:
              self.y_speed = 0
              # Estamos comprobando cuál de las plataformas es la más alta de las que están debajo, alineando con esta, y luego la tomamos somo apoyo:
              if p.rect.top < self.rect.bottom:
                  self.rect.bottom = p.rect.top
      elif self.y_speed < 0: # yendo hacia arriba
          for p in platforms_touched:
              self.y_speed = 0 # la velocidad vertical se amortigua al chocar con la pared
              self.rect.top = max(self.rect.top, p.rect.bottom) # alineando el borde superior contra los bordes inferiores de las paredes que se tocaron
 # el método "fire" (usamos la ubicación del jugador para crear una bala allí)
 def fire(self):
     bullet = Bullet('bullet.png', self.rect.right, self.rect.centery, 15, 20, 15)
     bullets.add(bullet)


# la clase del sprite del enemigo   
class Enemy(GameSprite):
 side = "left"
 def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
     # Llamada al constructor de la clase (Sprite):
     GameSprite.__init__(self, player_image, player_x, player_y, size_x, size_y)
     self.speed = player_speed


  #movimiento de un enemigo
 def update(self):
     if self.rect.x <= 420: #w1.wall_x + w1.wall_width
         self.side = "right"
     if self.rect.x >= win_width - 85:
         self.side = "left"
     if self.side == "left":
         self.rect.x -= self.speed
     else:
         self.rect.x += self.speed


# la clase del sprite de la bala  
class Bullet(GameSprite):
 def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
     # Llamada al constructor de la clase (Sprite):
     GameSprite.__init__(self, player_image, player_x, player_y, size_x, size_y)
     self.speed = player_speed
 #movimiento de un enemigo
 def update(self):
     self.rect.x += self.speed
     # desaparece después de alcanzar el borde de la pantalla
     if self.rect.x > win_width+10:
         self.kill()


# Crear una ventana
win_width = 700
win_height = 500
display.set_caption("Laberinto")
window = display.set_mode((win_width, win_height))
back = (119, 210, 223)# establecer el color según el esquema de color RGB


#creando un grupo de paredes
barriers = sprite.Group()


# crear un grupo de balas
bullets = sprite.Group()


# crear un grupo para los monstruos
monsters = sprite.Group()


# crear imágenes de las paredes
w1 = GameSprite('platform2.png',win_width / 2 - win_width / 3, win_height / 2, 300, 50)
w2 = GameSprite('platform2_v.png', 370, 100, 50, 400)


# añadiendo paredes al grupo
barriers.add(w1)
barriers.add(w2)


# crear sprites
packman = Player('hero.png', 5, win_height - 80, 80, 80, 0, 0)
final_sprite = GameSprite('pac-1.png', win_width - 85, win_height - 100, 80, 80)


monster1 = Enemy('cyborg.png', win_width - 80, 150, 80, 80, 5)
monster2 = Enemy('cyborg.png', win_width - 80, 230, 80, 80, 5)
# añadir un mosntruo al grupo
monsters.add(monster1)
monsters.add(monster2)


#la variable responsable de cómo terminó el juego
finish = False
# ciclo del juego
run = True
while run:
 # el ciclo se activa cada 0,05 segundos
 time.delay(50)
  # iterar sobre todos los eventos que pudieron haber ocurrido
 for e in event.get():
      if e.type == QUIT:
          run = False
      elif e.type == KEYDOWN:
          if e.key == K_LEFT:
              packman.x_speed = -5
          elif e.key == K_RIGHT:
              packman.x_speed = 5
          elif e.key == K_UP:
              packman.y_speed = -5
          elif e.key == K_DOWN:
              packman.y_speed = 5
          elif e.key == K_SPACE:
             packman.fire()


      elif e.type == KEYUP:
          if e.key == K_LEFT:
              packman.x_speed = 0
          elif e.key == K_RIGHT:
              packman.x_speed = 0
          elif e.key == K_UP:
              packman.y_speed = 0
          elif e.key == K_DOWN:
              packman.y_speed = 0


# comprobar que el juego todavía no haya finalizado
 if not finish:
     # actualizar el fondo cada iteración
     window.fill(back)# rellenar la ventana con color
    
     # lanzar los movimientos de sprites
     packman.update()
     bullets.update()


      # actualizarlas en una nueva ubicación en cada iteración del ciclo
     packman.reset()
     # dibujar las paredes 2
     #w1.reset()
     #w2.reset()
     bullets.draw(window)
     barriers.draw(window)
     final_sprite.reset()


     sprite.groupcollide(monsters, bullets, True, True)
     monsters.update()
     monsters.draw(window)
     sprite.groupcollide(bullets, barriers, True, False)


     # Comprobar la colisión del personaje con el enemigo y las paredes
     if sprite.spritecollide(packman, monsters, False):
         finish = True
         # calcular la relación de aspecto
         img = image.load('game-over_1.png')
         d = img.get_width() // img.get_height()
         window.fill((255, 255, 255))
         window.blit(transform.scale(img, (win_height * d, win_height)), (90, 0))


     if sprite.collide_rect(packman, final_sprite):
         finish = True
         img = image.load('thumb.jpg')
         window.fill((255, 255, 255))
         window.blit(transform.scale(img, (win_width, win_height)), (0, 0))
 display.update()
