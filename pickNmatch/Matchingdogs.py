import pygame
pygame.init()
screen = pygame.display.set_mode((600,600))
screen.fill("lightblue")
pygame.display.update()

Germanshepherd = pygame.image.load("pickNmatch/GerShepherd.jpg")
Goldenretriever = pygame.image.load("pickNmatch/GolRetriever.jpg")
Siberianhusky = pygame.image.load("pickNmatch/SibHusky.jpg")
Saintbernard = pygame.image.load("pickNmatch/StBernard.jpg")

screen.blit(Germanshepherd, (120,40))
screen.blit(Goldenretriever,(120,170))
screen.blit(Siberianhusky,(120,300))
screen.blit(Saintbernard,(120,430))

font = pygame.font.SysFont("Ariel",50)
text1 = font.render("Siberianhusky",True,"white")
screen.blit(text1,(290,70))
text2 = font.render("Germanshepherd",True,"white")
screen.blit(text2,(290,200))
text3 = font.render("Saintbernard",True,"white")
screen.blit(text3,(290,330))
text4 = font.render("Goldenretriever",True,"white")
screen.blit(text4,(290,460))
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
            
            
