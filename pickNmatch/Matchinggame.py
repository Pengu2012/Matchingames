import pygame
pygame.init()
screen = pygame.display.set_mode((600,600))
screen.fill("lightblue")
pygame.display.update()

candycrush = pygame.image.load("pickNmatch/Candycrush.jpg")
ludo = pygame.image.load("pickNmatch/Ludo.png")
subwaysurfers = pygame.image.load("pickNmatch/Subwaysurfers.png")
templerun = pygame.image.load("pickNmatch/Templerun.png")

screen.blit(candycrush, (120,40))
screen.blit(ludo,(120,170))
screen.blit(subwaysurfers,(120,300))
screen.blit(templerun,(120,430))

font = pygame.font.SysFont("Ariel",50)
text1 = font.render("SubwaySurfers",True,"white")
screen.blit(text1,(300,70))
text2 = font.render("CandyCrush",True,"white")
screen.blit(text2,(300,200))
text3 = font.render("TempleRun",True,"white")
screen.blit(text3,(300,330))
text4 = font.render("LuDo",True,"white")
screen.blit(text4,(300,460))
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
            
            
