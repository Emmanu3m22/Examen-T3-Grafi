import pygame
from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
from pygame.locals import *
from PIL import Image
import os

pygame.init()
pygame.mixer.init()

def load_texture(filename, max_size=1024):
    try:
        im = Image.open(filename)

        if max(im.size) > max_size:
            ratio = max_size / float(max(im.size))
            new_size = (int(im.size[0] * ratio), int(im.size[1] * ratio))
            im = im.resize(new_size, Image.LANCZOS)

        ix, iy = im.size
        image = im.tobytes("raw", "RGBA", 0, -1)

        glPixelStorei(GL_UNPACK_ALIGNMENT, 1)        
        texture_id = glGenTextures(1)
        glBindTexture(GL_TEXTURE_2D, texture_id)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_CLAMP_TO_EDGE)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_CLAMP_TO_EDGE)
        glTexImage2D(GL_TEXTURE_2D, 0, GL_RGBA, ix, iy, 0, GL_RGBA, GL_UNSIGNED_BYTE, image)
        err = glGetError()
        if err != 0:
            print("GL error después de glTexImage2D:", hex(err))
        # print("Textura cargada")
        return texture_id
    except Exception as e:
        print(f"Error cargando textura desde {filename}: {e}")
        return None

def draw_escenario(fileimage):
    texture_id = load_texture(fileimage)
    if texture_id is None:
        print(f"No se pudo cargar la textura: {fileimage}")
        return

    glEnable(GL_TEXTURE_2D)
    glBindTexture(GL_TEXTURE_2D, texture_id)
    glColor3f(1.0, 1.0, 1.0)
    glTexEnvi(GL_TEXTURE_ENV, GL_TEXTURE_ENV_MODE, GL_REPLACE)

    room_size = 20  # Tamaño de la habitación

    # Pared frontal
    glBegin(GL_QUADS)
    glTexCoord2f(0, 0); glVertex3f(-room_size, -room_size, -room_size)
    glTexCoord2f(1, 0); glVertex3f(room_size, -room_size, -room_size)
    glTexCoord2f(1, 1); glVertex3f(room_size, room_size, -room_size)
    glTexCoord2f(0, 1); glVertex3f(-room_size, room_size, -room_size)
    glEnd()

    # Pared trasera
    glBegin(GL_QUADS)
    glTexCoord2f(0, 0); glVertex3f(-room_size, -room_size, room_size)
    glTexCoord2f(1, 0); glVertex3f(room_size, -room_size, room_size)
    glTexCoord2f(1, 1); glVertex3f(room_size, room_size, room_size)
    glTexCoord2f(0, 1); glVertex3f(-room_size, room_size, room_size)
    glEnd()

    # Pared izquierda
    glBegin(GL_QUADS)
    glTexCoord2f(0, 0); glVertex3f(-room_size, -room_size, -room_size)
    glTexCoord2f(1, 0); glVertex3f(-room_size, -room_size, room_size)
    glTexCoord2f(1, 1); glVertex3f(-room_size, room_size, room_size)
    glTexCoord2f(0, 1); glVertex3f(-room_size, room_size, -room_size)
    glEnd()

    # Pared derecha
    glBegin(GL_QUADS)
    glTexCoord2f(0, 0); glVertex3f(room_size, -room_size, -room_size)
    glTexCoord2f(1, 0); glVertex3f(room_size, -room_size, room_size)
    glTexCoord2f(1, 1); glVertex3f(room_size, room_size, room_size)
    glTexCoord2f(0, 1); glVertex3f(room_size, room_size, -room_size)
    glEnd()

    # Techo
    glBegin(GL_QUADS)
    glTexCoord2f(0, 0); glVertex3f(-room_size, room_size, -room_size)
    glTexCoord2f(1, 0); glVertex3f(room_size, room_size, -room_size)
    glTexCoord2f(1, 1); glVertex3f(room_size, room_size, room_size)
    glTexCoord2f(0, 1); glVertex3f(-room_size, room_size, room_size)
    glEnd()

    # Piso
    glBegin(GL_QUADS)
    glTexCoord2f(0, 0); glVertex3f(-room_size, -room_size, -room_size)
    glTexCoord2f(1, 0); glVertex3f(room_size, -room_size, -room_size)
    glTexCoord2f(1, 1); glVertex3f(room_size, -room_size, room_size)
    glTexCoord2f(0, 1); glVertex3f(-room_size, -room_size, room_size)
    glEnd()

    glDisable(GL_TEXTURE_2D)

    # print("Textura aplicada")

paths = {
    0: os.path.join(os.path.dirname(__file__), "Fondo0.jpg"),
    1: os.path.join(os.path.dirname(__file__), "Fondo1.jpg"),
    2: os.path.join(os.path.dirname(__file__), "Fondo2.jpg"),
    3: os.path.join(os.path.dirname(__file__), "Fondo3.jpg"),
    4: os.path.join(os.path.dirname(__file__), "Fondo4.jpg"),
    5: os.path.join(os.path.dirname(__file__), "Fondo5.jpg"),
}

def preload_textures():
    # Cargar todas las rutas definidas en paths para que no se haga durante el dibujo
    for p in paths.values():
        if p and os.path.exists(p):
            load_texture(p)

def construir_escena(escena):
    path = paths.get(escena)
    draw_escenario(path)