import pinta 
from acciones import luces as lc
from acciones import texto as txt
from OpenGL.GLU import *
from OpenGL.GLUT import *
from OpenGL.GL import *
import mainPG
from coords import *


def pintar_figuras(escena):
    # print(escena)
    def original():
        """Manos arriba y piernas flexionados"""  
        pinta.pinta_prisma((M,N,O,P),(Q,S,T,R),[255,242,0,1])   
        

    def pose1():
        pass

    def pose2():
        pass
    def pose3():
        pass
        
    def pose4():
        pass

    def pose5():
        pass

    if escena == 0:
        original()
    elif escena == 1:
        pose1()
    elif escena == 2:
        pose2()
    elif escena == 3:
        pose3()
    elif escena == 4:
        pose4()
    elif escena == 5:
        pose5()

    # CABEZA
    pinta.pinta_esfera(B,1.05,[255,242,0,1])

    # PICO
    pinta.pinta_cono(I,J,0.3,[144,133,0,1])
    pinta.pinta_linea(K,J,[0,0,0,255])
    pinta.pinta_linea(L,J,[0,0,0,255])

    # GLOBOS OCULARES
    pinta.pinta_esfera(N1,0.2,[255,255,255,1])
    pinta.pinta_esfera(M1,0.2,[255,255,255,1])

    # CUERPO 
    pinta.pinta_esfera(A,1.4,[255,242,0,1])

    # CUELLO
    pinta.pinta_esfera(D,0.2,[255,242,0,1])
    pinta.pinta_cilindro_c(C,D,0.2,[255,242,0,1],False)
    pinta.pinta_esfera(C,0.2,[255,242,0,1])






def pintar_expresiones(expresion:int = 0):
    
    def normal():
        GL_PACK_COMPRESSED_BLOCK_DEPTH


    def ojo_grande():
        pass

    def asustado():
        pass
        
    def ver_izq():
        pass 

    def ver_der():
        pass

    def enojado():
        pass


    def sin_pupila():
       pass

    if expresion == 0:
        normal()

    elif expresion == 1:
        ojo_grande()

    elif expresion == 2:
        asustado()

    elif expresion == 3:
        ver_izq()
    elif expresion == 4:
        ver_der()
    elif expresion == 5:
        sin_pupila()
    #enojado()
    

def pintar_ladrillos():
   pass