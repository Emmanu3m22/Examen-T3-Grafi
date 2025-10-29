import pygame
import drawing as d
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import GLUT_DEPTH
import math
import pinta
import os
from acciones import luces as lc
from acciones import texto as txt
from sys import exit
from acciones import escenario as  sc
from acciones import sonido
import imagenes.textures as textures

# Configuración de la ventana
wind_width = 800
wind_height = 600

# Parámetros de la cámara
rho = 1.0
theta = 3.1199999999999966
phi = 1.700000000000004
valor_movimiento = 0.1
sensibilidad_mouse = 0.5
sensibilidad_camara = 0.02
pos_central = (wind_width // 2, wind_height // 2)
is_controlled_by_mouse = False

# Posición inicial de la cámara
eye_x, eye_y, eye_z = 8.6009986160787, 2.495244116195008, 0.01059759800023316
center_x, center_y, center_z = -0.991433641200495, -0.1288444942955286, 0.021411010850906312

# Variable global para controlar la escena
escena_actual = 0

# Variables para mostrar texto
mostrar_info = False
mostrar_instr = True

# Configuración de controles
camera_speed = 0.1
rotation_speed = 0.2
mouse_sensitivity = 0.1

# Variables para el movimiento de la cámara
camera_pos = [8.6009986160787, 2.495244116195008, 0.01059759800023316]  # [x, y_altura, z]
camera_rot = [0, 0]  # [pitch, yaw]

pygame.event.set_grab(True)
pygame.mouse.set_pos(pos_central)


class CamaraFPS:
    """
    Sistema de cámara en primera persona (FPS) para OpenGL.
    - Movimiento en plano XZ (WASD)
    - Y es la altura (Space/Shift)
    - Rotación con mouse (pitch y yaw)
    """
    def __init__(self, pos_inicial=[0, 2, 5], sensibilidad_mouse=0.1, velocidad=0.1):
        # Posición de la cámara en el espacio 3D
        self.pos = list(pos_inicial)
        
        # Rotación de la cámara [pitch, yaw]
        # pitch: rotación vertical (arriba/abajo) - limitado entre -90 y 90 grados
        # yaw: rotación horizontal (izquierda/derecha) - sin límite
        self.pitch = 0.0
        self.yaw = 0.0
        
        # Parámetros de control
        self.sensibilidad_mouse = sensibilidad_mouse
        self.velocidad = velocidad
        
    def procesar_mouse(self, dx, dy):
        """
        Procesa el movimiento del mouse para rotar la cámara.
        
        Args:
            dx: Desplazamiento horizontal del mouse
            dy: Desplazamiento vertical del mouse
        """
        # Actualizar yaw (rotación horizontal)
        self.yaw -= dx * self.sensibilidad_mouse
        
        # Actualizar pitch (rotación vertical) y limitar entre -89 y 89 grados
        self.pitch -= dy * self.sensibilidad_mouse
        self.pitch = max(-89.0, min(89.0, self.pitch))
    
    def procesar_teclado(self, keys, dt=1.0):
        """
        Procesa la entrada del teclado para mover la cámara.
        
        Args:
            keys: Estado de las teclas (pygame.key.get_pressed())
            dt: Delta time para movimiento independiente del framerate
        """
        velocidad_frame = self.velocidad * dt
        
        # Calcular vectores de dirección basados en el yaw
        yaw_rad = math.radians(self.yaw)
        
        # Vector forward (hacia donde mira la cámara en el plano XZ)
        forward_x = math.sin(yaw_rad)
        forward_z = -math.cos(yaw_rad)
        
        # Vector right (perpendicular a forward en el plano XZ)
        right_x = math.cos(yaw_rad)
        right_z = math.sin(yaw_rad)
        
        # Movimiento adelante/atrás (W/S)
        if keys[pygame.K_w]:
            self.pos[0] += forward_x * velocidad_frame
            self.pos[2] += forward_z * velocidad_frame
        if keys[pygame.K_s]:
            self.pos[0] -= forward_x * velocidad_frame
            self.pos[2] -= forward_z * velocidad_frame
        
        # Movimiento lateral (A/D)
        if keys[pygame.K_a]:
            self.pos[0] -= right_x * velocidad_frame
            self.pos[2] -= right_z * velocidad_frame
        if keys[pygame.K_d]:
            self.pos[0] += right_x * velocidad_frame
            self.pos[2] += right_z * velocidad_frame
        
        # Movimiento vertical (Space/Shift)
        if keys[pygame.K_SPACE]:
            self.pos[1] += velocidad_frame
        if keys[pygame.K_LSHIFT]:
            self.pos[1] -= velocidad_frame
    
    def aplicar(self):
        """
        Aplica la transformación de la cámara a la matriz de OpenGL.
        Debe llamarse después de glLoadIdentity() en GL_MODELVIEW.
        """
        glRotatef(-self.pitch, 1, 0, 0)  # Rotación vertical (pitch)
        glRotatef(-self.yaw, 0, 1, 0)    # Rotación horizontal (yaw)
        glTranslatef(-self.pos[0], -self.pos[1], -self.pos[2])
    
    def obtener_posicion(self):
        """Retorna la posición actual de la cámara."""
        return self.pos.copy()
    
    def obtener_direccion(self):
        """Retorna el vector de dirección hacia donde mira la cámara."""
        pitch_rad = math.radians(self.pitch)
        yaw_rad = math.radians(self.yaw)
        
        return [
            math.cos(pitch_rad) * math.sin(yaw_rad),
            math.sin(pitch_rad),
            -math.cos(pitch_rad) * math.cos(yaw_rad)
        ]

def setup_camera():
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(45, (wind_width / wind_height), 0.1, 100.0)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    gluLookAt(eye_x, eye_y, eye_z,  # Posición de la cámara
              eye_x + center_x, eye_y + center_y, eye_z + center_z,   # Punto al que mira la cámara
              0, 1, 0)   # Vector "up" - Ahora Y es arriba


def escalar_ventana(width, height):
    glViewport(0, 0, width, height)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(60.0, float(width) / float(height), 1.0, 200.0)
    glClearColor(1.0,1.0,1.0,1.0)
    glMatrixMode(GL_MODELVIEW)

def escena(nva_escena): 
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    # pinta.pinta_plano()
    d.pintar_figuras(nva_escena)
    d.pintar_expresiones(nva_escena)
    textures.construir_escena(nva_escena)
    if mostrar_instr:
        txt.dibujar_instruc()
    if mostrar_info:
        txt.draw_acerca_de()
    
    pygame.display.flip()

def main():
    global is_controlled_by_mouse, valor_movimiento, sensibilidad_camara
    global eye_x, eye_y, eye_z, center_x, center_y, center_z
    global mostrar_info, mostrar_instr


    
    # escalar_ventana(wind_width, wind_height)
    # setup_camera()
    textures.preload_textures()
    escena_actual = 0

    textures.construir_escena(0)
    sonido.play_sound(0)
    isSongOn = False

    # Configuración de la ventana
    wind_width = 800
    wind_height = 600
    
    pygame.init()
    pygame.display.set_mode((wind_width, wind_height), DOUBLEBUF | OPENGL)
    pygame.display.set_caption("Cámara FPS - Primera Persona")
    
    # Configurar OpenGL
    glEnable(GL_DEPTH_TEST)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(60.0, float(wind_width) / float(wind_height), 0.1, 100.0)
    glClearColor(0.5, 0.7, 1.0, 1.0)
    glMatrixMode(GL_MODELVIEW)
    
    # Crear la cámara FPS
    camara = CamaraFPS(
        pos_inicial=[0, 2, 5],
        sensibilidad_mouse=0.15,
        velocidad=2
    )
    
    # Configurar el mouse
    pygame.mouse.set_visible(False)
    pygame.event.set_grab(True)
    pos_central = (wind_width // 2, wind_height // 2)
    pygame.mouse.set_pos(pos_central)

    clock = pygame.time.Clock()

    while True:
        dt = clock.tick(60) / 1000.0  # Delta time en segundos
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                exit(0)
            elif event.type == KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    exit(0)
                elif event.key == pygame.K_0:
                    escena_actual = 0
                    sonido.play_sound(0)
                elif event.key == pygame.K_1:
                    escena_actual = 1
                    sonido.play_sound(1)
                    
                elif event.key == pygame.K_2:
                    escena_actual = 2
                    sonido.play_sound(2)
                    
                elif event.key == pygame.K_3:
                    escena_actual = 3
                    sonido.play_sound(3)
                    
                elif event.key == pygame.K_4:
                    escena_actual = 4
                    sonido.play_sound(4)
                    
                elif event.key == pygame.K_5:
                    escena_actual = 5
                    sonido.play_sound(5)
                    
                elif event.key == pygame.K_p:
                    if isSongOn:
                        sonido.stop_sound()
                    else:
                        sonido.play_sound(6)
                    isSongOn = not isSongOn
                elif event.key == pygame.K_i:
                    mostrar_info = not mostrar_info
                elif event.key == pygame.K_h:
                    mostrar_instr = not mostrar_instr
                    

        # Procesar movimiento del mouse
        dx, dy = pygame.mouse.get_rel()
        camara.procesar_mouse(dx, dy)
        pygame.mouse.set_pos(pos_central)
        
        # Procesar movimiento del teclado
        keys = pygame.key.get_pressed()
        camara.procesar_teclado(keys, dt)
        
        # Configurar la cámara
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()
        camara.aplicar()

        
        escena(escena_actual)  # Función que dibuja las figuras en cada frame
        
        pygame.time.Clock().tick(60)

if __name__ == "__main__":
    main()
