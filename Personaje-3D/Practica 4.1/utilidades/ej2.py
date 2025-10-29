import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
import math

# Configuración de la ventana
WIDTH, HEIGHT = 1200, 800

# Variables globales para rotación y control
rotation_x = 0
rotation_y = 0
auto_rotate = True
light_position = [5.0, 5.0, 5.0, 1.0]
light_angle = 0

# Tipos de iluminación (se pueden activar/desactivar)
ambient_enabled = True
diffuse_enabled = True
specular_enabled = True
spotlight_enabled = False

# Control de intensidad de luces
light0_intensity = 1.0  # Intensidad de luz principal (0.0 a 2.0)
ambient_intensity = 0.2  # Intensidad de luz ambiental global
spotlight_intensity = 1.0  # Intensidad del spotlight

def init_lighting():
    """Configura la iluminación inicial"""
    glEnable(GL_LIGHTING)
    glEnable(GL_LIGHT0)  # Luz principal
    glEnable(GL_LIGHT1)  # Luz secundaria (spotlight)
    glEnable(GL_DEPTH_TEST)
    glShadeModel(GL_SMOOTH)
    glEnable(GL_NORMALIZE)  # Normalizar las normales automáticamente
    
    # Luz ambiental global
    ambient_light = [0.2, 0.2, 0.2, 1.0]
    glLightModelfv(GL_LIGHT_MODEL_AMBIENT, ambient_light)
    
    # Configuración de LIGHT0 (luz principal direccional/puntual)
    glLightfv(GL_LIGHT0, GL_AMBIENT, [0.3, 0.3, 0.3, 1.0])
    glLightfv(GL_LIGHT0, GL_DIFFUSE, [1.0, 1.0, 1.0, 1.0])
    glLightfv(GL_LIGHT0, GL_SPECULAR, [1.0, 1.0, 1.0, 1.0])
    
    # Configuración de LIGHT1 (spotlight - luz focal)
    glLightfv(GL_LIGHT1, GL_AMBIENT, [0.0, 0.0, 0.0, 1.0])
    glLightfv(GL_LIGHT1, GL_DIFFUSE, [1.0, 0.8, 0.3, 1.0])  # Luz cálida
    glLightfv(GL_LIGHT1, GL_SPECULAR, [1.0, 1.0, 1.0, 1.0])
    glLightf(GL_LIGHT1, GL_SPOT_CUTOFF, 30.0)  # Ángulo del cono
    glLightf(GL_LIGHT1, GL_SPOT_EXPONENT, 10.0)  # Concentración
    glLightfv(GL_LIGHT1, GL_SPOT_DIRECTION, [0, -1, 0])
    
    # Atenuación para luces puntuales
    glLightf(GL_LIGHT0, GL_CONSTANT_ATTENUATION, 1.0)
    glLightf(GL_LIGHT0, GL_LINEAR_ATTENUATION, 0.05)
    glLightf(GL_LIGHT0, GL_QUADRATIC_ATTENUATION, 0.01)

def update_lighting():
    """Actualiza la posición de las luces"""
    glLightfv(GL_LIGHT0, GL_POSITION, light_position)
    
    # Posición del spotlight (luz focal desde arriba)
    spot_pos = [math.sin(light_angle) * 3, 5.0, math.cos(light_angle) * 3, 1.0]
    glLightfv(GL_LIGHT1, GL_POSITION, spot_pos)
    
    # Dirección del spotlight apuntando hacia el centro
    spot_dir = [-spot_pos[0], -spot_pos[1], -spot_pos[2]]
    glLightfv(GL_LIGHT1, GL_SPOT_DIRECTION, spot_dir)

def draw_sphere(x, y, z, color, radius=0.5):
    """Dibuja una esfera con propiedades de material específicas"""
    glPushMatrix()
    glTranslatef(x, y, z)
    
    # Material de la esfera
    glMaterialfv(GL_FRONT_AND_BACK, GL_AMBIENT, [color[0]*0.3, color[1]*0.3, color[2]*0.3, 1.0])
    glMaterialfv(GL_FRONT_AND_BACK, GL_DIFFUSE, [color[0], color[1], color[2], 1.0])
    glMaterialfv(GL_FRONT_AND_BACK, GL_SPECULAR, [1.0, 1.0, 1.0, 1.0])
    glMaterialf(GL_FRONT_AND_BACK, GL_SHININESS, 50.0)
    
    # Dibujar esfera usando quadric
    quad = gluNewQuadric()
    gluQuadricNormals(quad, GLU_SMOOTH)
    gluSphere(quad, radius, 32, 32)
    gluDeleteQuadric(quad)
    
    glPopMatrix()

def draw_cube(x, y, z, color, size=0.8):
    """Dibuja un cubo con normales para iluminación correcta"""
    glPushMatrix()
    glTranslatef(x, y, z)
    
    # Material del cubo
    glMaterialfv(GL_FRONT_AND_BACK, GL_AMBIENT, [color[0]*0.3, color[1]*0.3, color[2]*0.3, 1.0])
    glMaterialfv(GL_FRONT_AND_BACK, GL_DIFFUSE, [color[0], color[1], color[2], 1.0])
    glMaterialfv(GL_FRONT_AND_BACK, GL_SPECULAR, [0.5, 0.5, 0.5, 1.0])
    glMaterialf(GL_FRONT_AND_BACK, GL_SHININESS, 20.0)
    
    s = size / 2
    
    glBegin(GL_QUADS)
    
    # Cara frontal
    glNormal3f(0, 0, 1)
    glVertex3f(-s, -s, s)
    glVertex3f(s, -s, s)
    glVertex3f(s, s, s)
    glVertex3f(-s, s, s)
    
    # Cara trasera
    glNormal3f(0, 0, -1)
    glVertex3f(-s, -s, -s)
    glVertex3f(-s, s, -s)
    glVertex3f(s, s, -s)
    glVertex3f(s, -s, -s)
    
    # Cara superior
    glNormal3f(0, 1, 0)
    glVertex3f(-s, s, -s)
    glVertex3f(-s, s, s)
    glVertex3f(s, s, s)
    glVertex3f(s, s, -s)
    
    # Cara inferior
    glNormal3f(0, -1, 0)
    glVertex3f(-s, -s, -s)
    glVertex3f(s, -s, -s)
    glVertex3f(s, -s, s)
    glVertex3f(-s, -s, s)
    
    # Cara derecha
    glNormal3f(1, 0, 0)
    glVertex3f(s, -s, -s)
    glVertex3f(s, s, -s)
    glVertex3f(s, s, s)
    glVertex3f(s, -s, s)
    
    # Cara izquierda
    glNormal3f(-1, 0, 0)
    glVertex3f(-s, -s, -s)
    glVertex3f(-s, -s, s)
    glVertex3f(-s, s, s)
    glVertex3f(-s, s, -s)
    
    glEnd()
    glPopMatrix()

def draw_torus(x, y, z, color):
    """Dibuja un toro con iluminación"""
    glPushMatrix()
    glTranslatef(x, y, z)
    glRotatef(90, 1, 0, 0)
    
    # Material del toro
    glMaterialfv(GL_FRONT_AND_BACK, GL_AMBIENT, [color[0]*0.3, color[1]*0.3, color[2]*0.3, 1.0])
    glMaterialfv(GL_FRONT_AND_BACK, GL_DIFFUSE, [color[0], color[1], color[2], 1.0])
    glMaterialfv(GL_FRONT_AND_BACK, GL_SPECULAR, [0.8, 0.8, 0.8, 1.0])
    glMaterialf(GL_FRONT_AND_BACK, GL_SHININESS, 60.0)
    
    # Crear toro manualmente
    major_radius = 0.4
    minor_radius = 0.15
    major_steps = 32
    minor_steps = 16
    
    for i in range(major_steps):
        glBegin(GL_QUAD_STRIP)
        for j in range(minor_steps + 1):
            for k in range(2):
                s = (i + k) % major_steps
                t = j % minor_steps
                
                angle1 = 2 * math.pi * s / major_steps
                angle2 = 2 * math.pi * t / minor_steps
                
                x_pos = (major_radius + minor_radius * math.cos(angle2)) * math.cos(angle1)
                y_pos = (major_radius + minor_radius * math.cos(angle2)) * math.sin(angle1)
                z_pos = minor_radius * math.sin(angle2)
                
                nx = math.cos(angle2) * math.cos(angle1)
                ny = math.cos(angle2) * math.sin(angle1)
                nz = math.sin(angle2)
                
                glNormal3f(nx, ny, nz)
                glVertex3f(x_pos, y_pos, z_pos)
        glEnd()
    
    glPopMatrix()

def draw_light_indicator():
    """Dibuja un indicador para mostrar la posición de la luz"""
    glDisable(GL_LIGHTING)
    
    # Luz principal
    glPushMatrix()
    glTranslatef(light_position[0], light_position[1], light_position[2])
    glColor3f(1.0, 1.0, 0.0)
    quad = gluNewQuadric()
    gluSphere(quad, 0.15, 16, 16)
    gluDeleteQuadric(quad)
    glPopMatrix()
    
    # Spotlight
    if spotlight_enabled:
        spot_pos = [math.sin(light_angle) * 3, 5.0, math.cos(light_angle) * 3]
        glPushMatrix()
        glTranslatef(spot_pos[0], spot_pos[1], spot_pos[2])
        glColor3f(1.0, 0.8, 0.3)
        quad = gluNewQuadric()
        gluSphere(quad, 0.15, 16, 16)
        gluDeleteQuadric(quad)
        glPopMatrix()
    
    glEnable(GL_LIGHTING)

def draw_scene():
    """Dibuja todos los objetos de la escena"""
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    
    # Posicionar cámara
    gluLookAt(0, 3, 10, 0, 0, 0, 0, 1, 0)
    
    # Aplicar rotación de la escena
    glRotatef(rotation_x, 1, 0, 0)
    glRotatef(rotation_y, 0, 1, 0)
    
    # Actualizar iluminación
    update_lighting()
    
    # Dibujar objetos con diferentes colores
    # Fila superior: Esferas
    draw_sphere(-3, 2, 0, [1.0, 0.0, 0.0])  # Rojo
    draw_sphere(-1, 2, 0, [0.0, 1.0, 0.0])  # Verde
    draw_sphere(1, 2, 0, [0.0, 0.0, 1.0])   # Azul
    draw_sphere(3, 2, 0, [1.0, 1.0, 0.0])   # Amarillo
    
    # Fila media: Cubos
    draw_cube(-3, 0, 0, [1.0, 0.0, 1.0])    # Magenta
    draw_cube(-1, 0, 0, [0.0, 1.0, 1.0])    # Cyan
    draw_cube(1, 0, 0, [1.0, 0.5, 0.0])     # Naranja
    draw_cube(3, 0, 0, [0.5, 0.0, 1.0])     # Púrpura
    
    # Fila inferior: Toros
    draw_torus(-3, -2, 0, [0.8, 0.8, 0.8])  # Gris claro
    draw_torus(-1, -2, 0, [1.0, 0.7, 0.8])  # Rosa
    draw_torus(1, -2, 0, [0.5, 1.0, 0.5])   # Verde claro
    draw_torus(3, -2, 0, [0.7, 0.5, 0.3])   # Café
    
    # Plano base
    glPushMatrix()
    glTranslatef(0, -3, 0)
    glMaterialfv(GL_FRONT_AND_BACK, GL_AMBIENT, [0.1, 0.1, 0.1, 1.0])
    glMaterialfv(GL_FRONT_AND_BACK, GL_DIFFUSE, [0.3, 0.3, 0.3, 1.0])
    glMaterialfv(GL_FRONT_AND_BACK, GL_SPECULAR, [0.2, 0.2, 0.2, 1.0])
    glMaterialf(GL_FRONT_AND_BACK, GL_SHININESS, 10.0)
    
    glBegin(GL_QUADS)
    glNormal3f(0, 1, 0)
    glVertex3f(-10, 0, -10)
    glVertex3f(-10, 0, 10)
    glVertex3f(10, 0, 10)
    glVertex3f(10, 0, -10)
    glEnd()
    glPopMatrix()
    
    # Indicadores de luz
    draw_light_indicator()

def draw_text(x, y, text, font):
    """Dibuja texto en pantalla"""
    text_surface = font.render(text, True, (255, 255, 255))
    text_data = pygame.image.tostring(text_surface, "RGBA", True)
    glWindowPos2d(x, y)
    glDrawPixels(text_surface.get_width(), text_surface.get_height(),
                 GL_RGBA, GL_UNSIGNED_BYTE, text_data)

def draw_ui(font):
    """Dibuja la interfaz de usuario"""
    glDisable(GL_LIGHTING)
    glDisable(GL_DEPTH_TEST)
    
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    glOrtho(0, WIDTH, 0, HEIGHT, -1, 1)
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()
    
    # Información
    y_pos = HEIGHT - 30
    draw_text(10, y_pos, "CONTROLES:", font)
    y_pos -= 25
    draw_text(10, y_pos, "Flechas: Rotar escena", font)
    y_pos -= 25
    draw_text(10, y_pos, "SPACE: Auto-rotación", font)
    y_pos -= 25
    draw_text(10, y_pos, "A: Luz Ambiental", font)
    y_pos -= 25
    draw_text(10, y_pos, "D: Luz Difusa", font)
    y_pos -= 25
    draw_text(10, y_pos, "S: Luz Especular", font)
    y_pos -= 25
    draw_text(10, y_pos, "F: Spotlight (Focal)", font)
    y_pos -= 25
    draw_text(10, y_pos, "L: Mover luz principal", font)
    
    # Estado actual
    y_pos -= 40
    draw_text(10, y_pos, "ESTADO:", font)
    y_pos -= 25
    draw_text(10, y_pos, f"Ambiental: {'ON' if ambient_enabled else 'OFF'}", font)
    y_pos -= 25
    draw_text(10, y_pos, f"Difusa: {'ON' if diffuse_enabled else 'OFF'}", font)
    y_pos -= 25
    draw_text(10, y_pos, f"Especular: {'ON' if specular_enabled else 'OFF'}", font)
    y_pos -= 25
    draw_text(10, y_pos, f"Spotlight: {'ON' if spotlight_enabled else 'OFF'}", font)
    
    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)
    
    glEnable(GL_DEPTH_TEST)
    glEnable(GL_LIGHTING)

def main():
    global rotation_x, rotation_y, auto_rotate, light_position, light_angle
    global ambient_enabled, diffuse_enabled, specular_enabled, spotlight_enabled
    
    pygame.init()
    display = (WIDTH, HEIGHT)
    pygame.display.set_mode(display, DOUBLEBUF | OPENGL)
    pygame.display.set_caption("Demostración de Iluminación 3D - PyOpenGL")
    
    # Configurar perspectiva
    glMatrixMode(GL_PROJECTION)
    gluPerspective(45, (display[0] / display[1]), 0.1, 50.0)
    glMatrixMode(GL_MODELVIEW)
    
    # Inicializar iluminación
    init_lighting()
    
    # Configurar color de fondo
    glClearColor(0.1, 0.1, 0.15, 1.0)
    
    # Fuente para texto
    font = pygame.font.Font(None, 24)
    
    clock = pygame.time.Clock()
    running = True
    light_moving = False
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    auto_rotate = not auto_rotate
                elif event.key == pygame.K_a:
                    ambient_enabled = not ambient_enabled
                    if ambient_enabled:
                        glEnable(GL_LIGHT0)
                    else:
                        glDisable(GL_LIGHT0)
                elif event.key == pygame.K_d:
                    diffuse_enabled = not diffuse_enabled
                    if diffuse_enabled:
                        glLightfv(GL_LIGHT0, GL_DIFFUSE, [1.0, 1.0, 1.0, 1.0])
                    else:
                        glLightfv(GL_LIGHT0, GL_DIFFUSE, [0.0, 0.0, 0.0, 1.0])
                elif event.key == pygame.K_s:
                    specular_enabled = not specular_enabled
                    if specular_enabled:
                        glLightfv(GL_LIGHT0, GL_SPECULAR, [1.0, 1.0, 1.0, 1.0])
                    else:
                        glLightfv(GL_LIGHT0, GL_SPECULAR, [0.0, 0.0, 0.0, 1.0])
                elif event.key == pygame.K_f:
                    spotlight_enabled = not spotlight_enabled
                    if spotlight_enabled:
                        glEnable(GL_LIGHT1)
                    else:
                        glDisable(GL_LIGHT1)
                elif event.key == pygame.K_l:
                    light_moving = not light_moving
        
        # Control con teclado
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP]:
            rotation_x += 2
        if keys[pygame.K_DOWN]:
            rotation_x -= 2
        if keys[pygame.K_LEFT]:
            rotation_y -= 2
        if keys[pygame.K_RIGHT]:
            rotation_y += 2
        
        # Auto-rotación
        if auto_rotate:
            rotation_y += 0.5
        
        # Mover luz principal
        if light_moving:
            light_angle += 0.02
            light_position[0] = math.cos(light_angle) * 5
            light_position[2] = math.sin(light_angle) * 5
        
        # Mover spotlight
        if spotlight_enabled:
            light_angle += 0.01
        
        # Dibujar escena
        draw_scene()
        draw_ui(font)
        
        pygame.display.flip()
        clock.tick(60)
    
    pygame.quit()

if __name__ == "__main__":
    main()