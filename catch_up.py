from pygame import *

#создай окно игры
window = display.set_mode((700,500))
#задай фон сцены
display.set_caption('Доганялки')
background = transform.scale(image.load('background.png'),(700,500))
#создай 2 спрайта и размести их на сцене
background_sprite1 = transform.scale(image.load('sprite1.png'),(100,100))
background_sprite2 = transform.scale(image.load('sprite2.png'),(100,100))
game = True
#обработай событие «клик по кнопке "Закрыть окно"
clock = time.Clock()
FPS = 120

x1 = 100
y1 = 150
x2 = 100
y2 = 200
while game:
    for i in event.get():
        if i.type == QUIT:
            game = False
    window.blit(background,(0,0))
    window.blit(background_sprite1,(x1,y1))   
    window.blit(background_sprite2,(x2,y2))
    
    key_press = key.get_pressed()
    if key_press[K_LEFT]:
        x1 -= 10
    if key_press[K_RIGHT]:
        x1 += 10
    if key_press[K_UP]:
        y1 -= 10
    if key_press[K_DOWN]:
        y1 += 10
    if key_press[K_a]:
        x2 -= 10
    if key_press[K_d]:
        x2 += 10
    if key_press[K_w]:
        y2 -= 10
    if key_press[K_s]:
        y2 += 10
    
    
    
    
    
    clock.tick(FPS)
    display.update()     

