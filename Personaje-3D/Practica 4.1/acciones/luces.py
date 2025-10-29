import pygame
from OpenGL.GLU import *
from OpenGL.GLUT import *
from OpenGL.GL import *
import acciones.colores as cl

light_position = [0, 5.0, 0, 1.0]


def init_lighting(r,g,b):
    """Configura la iluminación inicial"""
    glEnable(GL_LIGHTING)
    # glEnable(GL_LIGHT0)  # Luz principal
    glEnable(GL_LIGHT1)  # Luz secundaria (spotlight)
    glEnable(GL_DEPTH_TEST)
    glShadeModel(GL_SMOOTH)
    glEnable(GL_NORMALIZE)  # Normalizar las normales automáticamente
    
    # Luz ambiental global
    ambient_light = [0.3, 0.3, 0.3, 1.0]
    glLightModelfv(GL_LIGHT_MODEL_AMBIENT, ambient_light)
    
    # # Configuración de LIGHT0 (luz principal direccional/puntual)
    # glLightfv(GL_LIGHT0, GL_AMBIENT, [0.5, 0.5, 0.5, 1.0])
    # glLightfv(GL_LIGHT0, GL_DIFFUSE, [1.0, 1.0, 1.0, 1.0])
    # glLightfv(GL_LIGHT0, GL_SPECULAR, [1.0, 1.0, 1.0, 1.0])
    
    # Configuración de LIGHT1 (spotlight - luz focal)
    glLightfv(GL_LIGHT1, GL_AMBIENT, [0.0, 0.0, 0.0, 1.0])
    glLightfv(GL_LIGHT1, GL_DIFFUSE, [1.0, 0.8, 0.3, 1.0])  # Luz cálida
    glLightfv(GL_LIGHT1, GL_SPECULAR, [1.0, 1.0, 1.0, 1.0])
    glLightf(GL_LIGHT1, GL_SPOT_CUTOFF, 45.0)  # Ángulo del cono
    glLightf(GL_LIGHT1, GL_SPOT_EXPONENT, 10.0)  # Concentración
    glLightfv(GL_LIGHT1, GL_SPOT_DIRECTION, [0, -1, 0])
    
    # # Atenuación para luces puntuales
    # glLightf(GL_LIGHT0, GL_CONSTANT_ATTENUATION, 1.0)
    # glLightf(GL_LIGHT0, GL_LINEAR_ATTENUATION, 0.05)
    # glLightf(GL_LIGHT0, GL_QUADRATIC_ATTENUATION, 0.01)

    """Actualiza la posición de las luces"""
    # glLightfv(GL_LIGHT0, GL_POSITION, light_position)
    
    # Posición del spotlight (luz focal desde arriba)
    spot_pos = [0, 0.0, 5.0, 1.0]
    glLightfv(GL_LIGHT1, GL_POSITION, spot_pos)
    
    # Dirección del spotlight apuntando hacia el centro
    spot_dir = [-spot_pos[0], -spot_pos[1], -spot_pos[2]]
    glLightfv(GL_LIGHT1, GL_SPOT_DIRECTION, spot_dir)

    cl.lightning = True

