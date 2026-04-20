import time 
import pygame 
from tkinter import* 
from tkinter import messagebox 

Tk().wm_withdraw()
pygame.init() 

qwerty = pygame.display.set_mode((960,360))
pygame.display.set_caption("text")
shreet = pygame.font.SysFont("lucida consola",200)
shreet2 = shreet.render("Prank virus",1,(255,255,255))

while True: 
    for event in pygame.event.get(): 
        if event.type == pygame.QUIT: 
            pygame.quit() 
            time.sleep(0.10) 
            qwerty = pygame.display.set_mode((960,360))  
            pygame.display.set_caption("text")  
            messagebox.showerror('xddd','clearning your pc') 
    qwerty.blit(shreet2,(100,100))
    pygame.display.update() 








