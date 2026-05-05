import pygame

pygame.init()
x=600
y=700
screen=pygame.display.set_mode((x,y))
image=pygame.image.load(r"C:\Users\muham\OneDrive\Pictures\Desktop\Jet learn WANIYA\pro game developer\birthday animatiopns\images\im1.jpg")
running=True
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False

    screen.blit(image,(0,0))
    pygame.display.update()
