import pygame
pygame.init()
screen = pygame.display.set_mode((700,700))
screen.fill("lightblue")
pygame.display.update()

candycrush = pygame.image.load("pickNmatch/Candycrush.jpg")
ludo = pygame.image.load("pickNmatch/Ludo.png")
subwaysurfers = pygame.image.load("pickNmatch/Subwaysurfers.png")
templerun = pygame.image.load("pickNmatch/Templerun.png")
tetris = pygame.image.load("pickNmatch/Tetris.jpg")
flappybird = pygame.image.load("pickNmatch/Flappybird.jpg")

screen.blit(candycrush, (120,50))
screen.blit(ludo,(120,150))
screen.blit(subwaysurfers,(120,250))
screen.blit(templerun,(120,350))
screen.blit(tetris,(120,450))
screen.blit(flappybird,(120,550))

font = pygame.font.SysFont("Ariel",50)
text1 = font.render("SubwaySurfers",True,"white")
screen.blit(text1,(300,80))
text2 = font.render("TetRis",True,"white")
screen.blit(text2,(300,180))
text3 = font.render("TempleRun",True,"white")
screen.blit(text3,(300,280))
text4 = font.render("FlappyBird",True,"white")
screen.blit(text4,(300,380))
text5 = font.render("LuDo",True,"white")
screen.blit(text5,(300,480))
text6 = font.render("CandyCrush",True,"white")
screen.blit(text6,(300,580))
pygame.display.update()


while True:
    for i in pygame.event.get():
        if i.type == pygame.QUIT: 
            exit()
        if i.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()
            pygame.draw.circle(screen,"blue",(pos),10,0)
            pygame.display.update()
        if i.type == pygame.MOUSEBUTTONUP:
            pos2 = pygame.mouse.get_pos()
            pygame.draw.line(screen,"darkblue",(pos),(pos2),5)
            pygame.draw.circle(screen,"blue",(pos2),10,0)
            pygame.display.update()
            
            
