import pygame
from OpenGL.GLU import *
from OpenGL.GLUT import *
from OpenGL.GL import *

def draw_text(text, posx, posy, posz, fontsize, r, g, b, rb, gb, bb):
    """Bb color bg"""
    font = pygame.font.Font(None,fontsize) #Genera el tamaño de la fuente
    text_surface = font.render(text,True,(r,g,b),(rb,gb,bb)) #Genera los colores
    text_data= pygame.image.tostring(text_surface,"RGBA",True) #El dato 
    glRasterPos3d(posx,posy,posz) #Las posiciones del texto
    glDrawPixels(text_surface.get_width(), text_surface.get_height(),GL_RGBA, GL_UNSIGNED_BYTE,text_data)

def draw_text_screen(text, x_px, y_px, fontsize=24, color=(255,255,255), bg=None):
    """Dibuja texto en coordenadas de ventana (x_px, y_px) con origen en la esquina superior izquierda."""
    font = pygame.font.Font(None, fontsize)
    if bg is None:
        text_surface = font.render(text, True, color)
    else:
        text_surface = font.render(text, True, color, bg)
    w, h = text_surface.get_size()
    data = pygame.image.tostring(text_surface, "RGBA", True)

    # Obtener altura del viewport para convertir a coordenadas OpenGL (origen abajo)
    viewport = glGetIntegerv(GL_VIEWPORT)
    win_h = viewport[3]

    # Ajustar y para que y_px sea desde la parte superior
    ogl_y = win_h - y_px - h

    # Asegurar alineación de bytes
    glPushAttrib(GL_PIXEL_MODE_BIT)
    glPixelStorei(GL_UNPACK_ALIGNMENT, 1)
    try:
        # glWindowPos2i coloca la posición del raster en coordenadas de ventana
        glWindowPos2i(int(x_px), int(ogl_y))
        glDrawPixels(w, h, GL_RGBA, GL_UNSIGNED_BYTE, data)
    except Exception:
        # Utiliza glRasterPos si glWindowPos no está disponible
        glRasterPos2f((2.0 * x_px) / viewport[2] - 1.0, (2.0 * ogl_y) / viewport[3] - 1.0)
        glDrawPixels(w, h, GL_RGBA, GL_UNSIGNED_BYTE, data)
    finally:
        glPopAttrib()


def draw_multiline_screen(lines, x_px, y_px, fontsize=24, line_spacing=None, color=(255,255,255), bg=None):
    if line_spacing is None:
        line_spacing = int(fontsize * 1.2)
    for i, line in enumerate(lines):
        draw_text_screen(line, x_px, y_px + i * line_spacing, fontsize, color, bg)

def dibujar_instruc():
    instrucciones = [
        "Controles del programa:",
        "Tecla 0: Bill original",
        "Tecla 1: Bill hipnotizado",
        "Tecla 2: Bill asustado",
        "Tecla 3: Bill casual 1",
        "Tecla 4: Bill casual 2",
        "Tecla 5: Bill poseído",
        "Tecla I: Acerca de",
        "Teclas Space/Shift: Subir/Bajar cámara",
        "Tecla P: Reproducir/Detener sonido",
        "Teclas W/A/S/D: Mover cámara",
        "Tecla H: Ocultar/Mostrar instrucciones"
    ]
    
    draw_multiline_screen(instrucciones, 10, 10, fontsize=20, color=(0,0,0), bg=(255,255,255))

def draw_acerca_de():
    info = [
        "Hecho por:",
        "Emmanuel Morales Orihuela",
        "Canción: We'll meet again - Vera Lynn"
    ]
    draw_multiline_screen(info, 5, 400, fontsize=20, color=(255,255,255), bg=(0,0,0))
