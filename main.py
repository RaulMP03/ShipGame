import pygame

print("Setup Started")
pygame.init()
window = pygame.display.set_mode(size=(1280, 720))
print("Setup Completed")

while True:
    # Check for all events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit() # Close Window
            quit() # End Pygame