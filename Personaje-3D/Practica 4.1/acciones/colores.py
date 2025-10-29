import pygame
from OpenGL.GLU import *
from OpenGL.GLUT import *
from OpenGL.GL import *

lightning = False

def set_negro():
    vec_ambiente = [0.0,0.0,0.0,1.0]
    vec_difusion = [0.0,0.0,0.0,1.0]
    vec_especular = [0.0,0.0,0.0,1.0]
    brillo = 12.5 

    glMaterialfv(GL_FRONT_AND_BACK, GL_AMBIENT, vec_ambiente)
    glMaterialfv(GL_FRONT_AND_BACK, GL_DIFFUSE, vec_difusion)
    glMaterialfv(GL_FRONT_AND_BACK, GL_SPECULAR, vec_especular)
    glMaterialfv(GL_FRONT_AND_BACK,GL_SHININESS, brillo)
    

def set_naranja(vec_ambiente=[1.0,0.5,0.0,1.0], vec_difusion=[1.0,0.5,0.0,1.0]):
    vec_especular = [0.0,0.0,0.0,1.0]
    brillo = 12.0

    glMaterialfv(GL_FRONT_AND_BACK, GL_AMBIENT, vec_ambiente)
    glMaterialfv(GL_FRONT_AND_BACK, GL_DIFFUSE, vec_difusion)
    glMaterialfv(GL_FRONT_AND_BACK, GL_SPECULAR, vec_especular)
    glMaterialfv(GL_FRONT_AND_BACK,GL_SHININESS, brillo)

def set_morado():
    vec_ambiente = [115/255,43/255,245/25,1.0]
    vec_difusion = [115/255,43/255,245/25,1.0]
    vec_especular = [0.0,0.0,0.0,1.0]
    brillo = 12.0

    glMaterialfv(GL_FRONT_AND_BACK, GL_AMBIENT, vec_ambiente)
    glMaterialfv(GL_FRONT_AND_BACK, GL_DIFFUSE, vec_difusion)
    glMaterialfv(GL_FRONT_AND_BACK, GL_SPECULAR, vec_especular)
    glMaterialfv(GL_FRONT_AND_BACK,GL_SHININESS, brillo)

def set_color(color=[0.0,0.0,0.0,0.1], brillo = 50.0):
    """color es un vector que contiene los valores RGBA de 0 a 255"""
    color = normColorRGBA(color[0],color[1],color[2],color[3])

    if lightning:
        # Material del cubo
        glMaterialfv(GL_FRONT, GL_AMBIENT, [color[0]*0.3, color[1]*0.3, color[2]*0.3, 1.0]) # ¿Por qué se multiplica todo por 0.3?
        glMaterialfv(GL_FRONT, GL_DIFFUSE, [color[0], color[1], color[2], 1.0])
        glMaterialfv(GL_FRONT, GL_SPECULAR, [0.5, 0.5, 0.5, 1.0])
        glMaterialf(GL_FRONT, GL_SHININESS, 1.0)
    else:
        glColor3f(color[0], color[1], color[2]) 

    

def normColorRGBA(r,g,b,a):
    return [r/255,g/255,b/255,a/255]
