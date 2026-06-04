import pygame
import math

from movel_pen import points, faces

WIDTH, HEIGHT = 400, 400
SPEED_M, SPEED_A = 0.001, 0.0001
FPS = 60

cam_x, cam_y, cam_z = 0, 0, 0
yaw, pitch = 0, 0

def project(point):
    x, y, z = point
    if z < 0.1:
        z = 0.1
    
    fov = 250
    x0 = (x / z) * fov + (WIDTH / 2)
    y0 = -((y / z) * fov) + (HEIGHT / 2)
    return (x0, y0)

def rotate_y(point, angle):
    x, y, z = point
    cos_a, sin_a = math.cos(angle), math.sin(angle)
    return (x * cos_a - z * sin_a, y, x * sin_a + z * cos_a)

def rotate_x(point, angle):
    x, y, z = point
    cos_a, sin_a = math.cos(angle), math.sin(angle)
    return (x, y * cos_a + z * sin_a, -y * sin_a + z * cos_a)
    

def move(point, speed, direct):
    x, y, z = point
    x1, y1, z1 = direct
    
    return (x+x1*speed, y+y1*speed, z+z1*speed)

## MOVEMENT LOGIC ##
def key_pressed(keys):
    x,y,z = 0, 0, 0
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        x = 1
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        x = -1
    if keys[pygame.K_UP] or keys[pygame.K_w]:
        z = -1
    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        z = +1
    if keys[pygame.K_SPACE]:
        y = -1
    if keys[pygame.K_LSHIFT]:
        y = 1

    return (x, y, z)

def move_world(keys, mouse, dt):
    global yaw, pitch, cam_x, cam_y, cam_z
    
    angle_speed = SPEED_A * dt
    speed = SPEED_M * dt
    
    dx, dy = mouse

    yaw += -dx * angle_speed
    pitch += dy * angle_speed

    # max_pitch = math.radians(89)
    # pitch = max(-max_pitch, min(max_pitch, pitch))

    tp = key_pressed(keys) 
    cam_x -= tp[0] * speed
    cam_y -= tp[1] * speed
    cam_z -= tp[2] * speed


def draw_on_screen(screen, points, faces):
    list_act = []
    
    for point in points:
        tx = point[0] - cam_x
        ty = point[1] - cam_y
        tz = point[2] - cam_z

        rx, ry, rz = rotate_y((tx, ty, tz), -yaw)
        rx, ry, rz = rotate_x((rx, ry, rz), pitch)

        x, y = project((rx, ry, rz))
        list_act.append([x, y])

    for face in faces:
        x, y = list_act[face[0]]
        x1, y1 = list_act[face[1]]
        draw_line(screen, (x, y), (x1, y1))

## DRAWING LOGIC ##
def draw_dot(screen, pos):
    x, y = pos
    color = (255, 0, 0)
    width, height = 10,10
    pygame.draw.rect(screen, color, (x,y,width, height), width=0, border_radius=0)

def draw_line(screen, coord1, coord2):
    color = (0, 255, 0)
    pygame.draw.line(screen, color, coord1, coord2, width=1)

## DRAWING LOGIC ##

class GAME:
    def __init__(self):
        super().__init__()
        pygame.init()

        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("zumbibu")
        self.bg = (255, 255, 255)

        self.clock = pygame.time.Clock()

        pygame.event.set_grab(True)
        pygame.mouse.set_visible(False)

    def main_loop(self):
        run = True
        while run:
            dt = self.clock.tick(FPS)
            
            # 1. Capture events for this frame
            events = pygame.event.get()
            mouse = (0,0)
            for event in events:
                if event.type == pygame.QUIT:
                    run = False
                if event.type == pygame.MOUSEMOTION:
                    mouse = event.rel 

            self.screen.fill(self.bg)

            keys = pygame.key.get_pressed()

            # chekc pressed kwys
            # move player
            move_world(keys, mouse, dt)
            # project
            draw_on_screen(self.screen, points, faces)

            # draw

            pygame.display.update()

        pygame.quit()

if __name__=="__main__":
    game = GAME()
    game.main_loop()