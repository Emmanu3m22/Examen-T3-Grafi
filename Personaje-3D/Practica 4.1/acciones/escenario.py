import pygame
from OpenGL.GLUT import *
from OpenGL.GLU import *
from OpenGL.GL import *
from PIL import Image
from pygame.locals import *

pygame.init()
pygame.mixer.init()

def cargar_imagen(filename):
    img = Image.open(filename)
    ix, iy, image = img.size[0], img.size[1], img.tobytes("raw", "RGBX", 0, -1)

    texture_id = glGenTextures(1)
    glBindTexture(GL_TEXTURE_2D, texture_id)
    glPixelStorei(GL_UNPACK_ALIGNMENT, 1)
    glTexImage2D(GL_TEXTURE_2D, 0, GL_RGB, ix, iy, 0, GL_RGBA, GL_UNSIGNED_BYTE, image)
    glTexParameterf(GL_TEXTURE_2D, GL_TEXTURE_WRAP_S,GL_REPEAT) # wrap significa que va a ocupar todo el espacio asignado
    glTexParameterf(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T,GL_REPEAT)
    glTexParameterf(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER,GL_LINEAR)
    glTexParameterf(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER,GL_LINEAR)

    return texture_id
def draw_wall():
    pass

def draw_scenario(fileImage):
    glEnable(GL_TEXTURE_2D)
    # glBindTexture(GL_TEXTURE_2D, cargar_imagen(fileImage))
    cargar_imagen(fileImage)
    tam = 30

    # Cara frontal
    glBegin(GL_QUADS)
    glColor(1,1,1)
    glTexCoord2f(0,0); glVertex3f(-tam,0,tam)      # Esquina inferior izquierda
    glTexCoord2f(1,0); glVertex3f(tam,0,tam)       # Esquina inferior derecha
    glTexCoord2f(1,1); glVertex3f(tam,tam*2,tam)   # Esquina superior derecha
    glTexCoord2f(0,1); glVertex3f(-tam,tam*2,tam)  # Esquina superior izquierda
    glEnd()
 
    # Cara lateral derecha
    glBegin(GL_QUADS)
    glColor(1,1,1)
    glTexCoord2f(0,0)
    glVertex3f(tam,0,tam)     # Esquina inferior izquierda
    glTexCoord2f(1,0)
    glVertex3f(tam,0,-tam)    # Esquina inferior derecha
    glTexCoord2f(1,1)
    glVertex3f(tam,tam*2,-tam)  # Esquina superior derecha
    glTexCoord2f(0,1)
    glVertex3f(tam,tam*2,tam)   # Esquina superior izquierda
    glEnd()
 
    # Cara trasera
    glBegin(GL_QUADS)
    glColor(1,1,1)
    glTexCoord2f(0,0)
    glVertex3f(tam,0,-tam)    # Esquina inferior izquierda
    glTexCoord2f(1,0)
    glVertex3f(-tam,0,-tam)   # Esquina inferior derecha
    glTexCoord2f(1,1)
    glVertex3f(-tam,100,-tam) # Esquina superior derecha
    glTexCoord2f(0,1)
    glVertex3f(tam,tam*2,-tam)  # Esquina superior izquierda
    glEnd()
 
    # Cara lateral izquierda
    glBegin(GL_QUADS)
    glColor(1,1,1)
    glTexCoord2f(0,0)
    glVertex3f(-tam,0,-tam)   # Esquina inferior izquierda
    glTexCoord2f(1,0)
    glVertex3f(-tam,0,tam)    # Esquina inferior derecha
    glTexCoord2f(1,1)
    glVertex3f(-tam,tam*2,tam)  # Esquina superior derecha
    glTexCoord2f(0,1)
    glVertex3f(-tam,tam*2,-tam) # Esquina superior izquierda
    glEnd()
