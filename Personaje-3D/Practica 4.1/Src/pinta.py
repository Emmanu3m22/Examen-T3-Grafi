import pygame
from OpenGL.GLU import *
from OpenGL.GLUT import *
from OpenGL.GL import *


import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from acciones import colores as cl
from acciones import luces as lc
from acciones import objeto as obj
from acciones import texto as txt
from acciones import sonido as sn
import drawing as d

#Variables globales
posX = 0
posY = 0
posZ = 1
lightning = False



def pinta_esfera(pos=(0,0,0), radius=3, color = [0,162,232,255]):
    """Algoritmo que siempre se va a usar para pintar algo."""
    glEnable(GL_DEPTH_TEST)
    glPushMatrix()
    glTranslatef(0.0,1.5,0.0)
    glTranslatef(pos[0],pos[1],pos[2])

    cl.set_color(color,10)

    quad = gluNewQuadric()
    gluQuadricNormals(quad, GLU_SMOOTH)
    gluSphere(quad, radius, 32, 32)
    gluDeleteQuadric(quad)
    
    glPopMatrix()

def pinta_piramide(vertices, pHeight, color = [0,162,232,255]):
    """Algoritmo que siempre se va a usar para pintar algo."""
    glEnable(GL_DEPTH_TEST)
    glPushMatrix()
    glTranslatef(0.0,1.5,0.0)
    cl.set_color(color,10)
    obj.draw_pyramid(vertices,pHeight)
    glPopMatrix()

def pinta_cono(pi, pf,radius, color=[0,0,0,255]):
    """Algoritmo que siempre se va a usar para pintar algo."""
    glEnable(GL_DEPTH_TEST)
    glPushMatrix()
    glTranslatef(0.0,1.5,0.0)
    
    cl.set_color(color,10)
    obj.draw_cone(pi,pf,radius,40)
    glPopMatrix()

def pinta_cilindro(pi, pf,radius = 2, color=[100,245,96,255], closed = True):
    """Método que dibuja un cilindro recto"""
    glPushMatrix()
    glTranslatef(0.0,1.5,0.0)
    cl.set_color(color,10)
    obj.draw_cylinder_(pi,pf,radius,closed)
    glPopMatrix()

def pinta_prisma(rect1, rect2, color=[100,245,96,255]):
    """Método que dibuja un cilindro recto"""
    glPushMatrix()
    glTranslatef(0.0,1.5,0.0)
    # cl.set_color(color,10)
    # obj.draw_prism(rect1, rect2, color=color)
    obj.dibujar_prisma(rect1,rect2,color)
    glPopMatrix()


def pinta_cilindro_c(pi, pf,radius = 2, color=[100,245,96,255], closed = True):
    """Método que utiliza un algoritmo más complejo para cilindros con cierta inclinación."""
    glEnable(GL_DEPTH_TEST)
    glPushMatrix()
    glTranslatef(0.0,1.5,0.0)
    cl.set_color(color,10)
    obj.draw_cylinder_(pi,pf,radius, closed)
    glPopMatrix()

def pinta_linea(pi, pf, color = [0,0,0,255]):
    """Algoritmo que siempre se va a usar para pintar algo."""
    glEnable(GL_DEPTH_TEST)
    glPushMatrix()
    glTranslatef(0.0,1.5,0.0)
    cl.set_color(color,10)
    obj.draw_line(pi, pf)

    glPopMatrix()

def pinta_circulo(radius = 2, z = 2, pos = (0,0,0)):
    glEnable(GL_DEPTH_TEST)
    glPushMatrix()
    glTranslatef(0.0,1.5,0.0)
    color = [100,245,96,255]
    cl.set_color(color,10)
    obj.draw_circle(radius,40,(0.0,0.0),(0,162,232),z)
    glPopMatrix()

def pinta_xyz():
    glEnable(GL_DEPTH_TEST)
    glPushMatrix()
    glTranslatef(0.0,1.5,0.0)
    vec_material_diffuse = [1.0, 0.5, 0.0, 1.0]
    glMaterialfv(GL_FRONT, GL_DIFFUSE, vec_material_diffuse)
    obj.draw_lines()
    glPopMatrix()

def pinta_plano():
    glEnable(GL_DEPTH_TEST)
    glPushMatrix()
    glTranslatef(0.0,1.5,0.0)
    vec_material_diffuse = [1.0, 0.5, 0.0, 1.0]
    glMaterialfv(GL_FRONT, GL_DIFFUSE, vec_material_diffuse)
    obj.draw_plane(100.0)
    glPopMatrix()

def pinta_arco(radius, stAng, endAng):
    glEnable(GL_DEPTH_TEST)
    glPushMatrix()
    glTranslatef(0.0,1.5,0.0)
    # glTranslatef(pos[0],pos[1],pos[2])
    cl.set_color([0,0,0,255], 12)
    obj.draw_arc(radius, stAng, endAng, 60)
    glPopMatrix()

def pinta_arco_p(p1,p2,p3,color=[0,0,0,255]):
    glEnable(GL_DEPTH_TEST)
    glPushMatrix()
    glTranslatef(0.0,1.5,0.0)   
    cl.set_color(color, 12)
    obj.draw_arc_between_points(p1,p2,p3,50)
    glPopMatrix()

def pinta_puntos(points,color=[0,0,0,255]):
    glEnable(GL_DEPTH_TEST)
    glPushMatrix()
    glTranslatef(0.0,1.5,0.0)
    cl.set_color(color, 12)
    obj.draw_points(points)
    glPopMatrix()
