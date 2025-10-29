from OpenGL.GLU import *
from OpenGL.GLUT import *
from OpenGL.GL import *
from pygame.locals import *
from acciones.colores import set_color
import math
import numpy as np

def format_color(color):
    """Retorna un color rgb en cantidades de 0 a 1"""
    return(color[0]/255, color[1]/255, color[2]/255)

def draw_points(points):
    glPointSize(5)
    glBegin(GL_POINTS)
    for p in points:
        glVertex3fv(p)
    glEnd()

def draw_sphere(radius, slices, segments):
    """Slices es en vertical, segments horizontal"""
    for i in range(slices+1):
        lat0 = math.pi * (-0.5+i/slices)
        z0 = radius*math.sin(lat0)
        zr0 = radius*math.cos(lat0)

        lat1 = math.pi * (-0.5+(i+1)/slices)
        z1 = radius*math.sin(lat1)
        zr1 = radius*math.cos(lat1)

        glBegin(GL_QUAD_STRIP)
        for j in range(segments+1):
            lng = 2 * math.pi * j / segments
            x = zr0 * math.cos(lng)
            y = zr0 * math.sin(lng)
            glNormal3f(x,y,z0)
            glVertex3f(x,y,z0)

            x = zr1 * math.cos(lng)
            y = zr1 * math.sin(lng)
            glNormal3f(x,y,z1)
            glVertex3f(x,y,z1)
        glEnd()

def draw_pyramid(vertices, pHeight):
    glBegin(GL_POLYGON)
    for point in vertices:
        #glVertex3fv(point[0], point[1],point[2])
        glVertex3fv(point)
    glEnd()
    
    lados = len(vertices)
    i = 0
    glBegin(GL_TRIANGLES)
    for point in vertices:
        if i == lados -1:
            point2 = vertices[0]
        else:
            point2 = vertices[i+1]
        glVertex3fv(point)
        glVertex3fv(point2)
        glVertex3fv(pHeight)
        i += 1
    glEnd()

def draw_lines():
    """Método que dibuja líneas de referencia para la escena"""
    glBegin(GL_LINES)
    glVertex3f(0.0, 0.0, 0.0)
    glVertex3f(50.0, 0.0, 0.0)
    glEnd()

    glBegin(GL_LINES)
    glVertex3f(0.0, 0.0, 0.0)
    glVertex3f(0.0, 50.0, 0.0)
    glEnd()

    glBegin(GL_LINES)
    glVertex3f(0.0, 0.0, 0.0)
    glVertex3f(0.0, 0.0, 50.0)
    glEnd()

def draw_cone(p1, p2, radius, tapas):
    """
    Dibuja un cilindro entre dos puntos en el espacio 3D
    
    Args:
        p1: Punto inicial (x, y, z) como tupla o lista
        p2: Punto final (x, y, z) como tupla o lista
        color: Color RGB como tupla o lista [r, g, b]
        radius: Radio del cilindro (default=0.1)
    """
    # Convertir puntos a arrays de numpy
    p1 = np.array(p1, dtype=float)
    p2 = np.array(p2, dtype=float)
    
    # Calcular el vector dirección y la longitud del cilindro
    direction = p2 - p1
    length = np.linalg.norm(direction)
    
    # Si los puntos son iguales, no dibujar nada
    if length < 1e-6:
        return
    
    # Normalizar el vector dirección
    direction = direction / length
    
    # El cilindro en GLU se dibuja a lo largo del eje Z positivo
    # Necesitamos calcular el eje de rotación y el ángulo
    z_axis = np.array([0.0, 0.0, 1.0])
    
    # Calcular el eje de rotación (producto cruz)
    rotation_axis = np.cross(z_axis, direction)
    rotation_axis_length = np.linalg.norm(rotation_axis)
    
    # Calcular el ángulo de rotación (producto punto)
    angle = np.arccos(np.clip(np.dot(z_axis, direction), -1.0, 1.0))
    angle_degrees = np.degrees(angle)
    
    
    
    # Trasladar al punto inicial
    glTranslatef(p1[0], p1[1], p1[2])
    
    # Rotar si es necesario (cuando los vectores no son paralelos)
    if rotation_axis_length > 1e-6:
        rotation_axis = rotation_axis / rotation_axis_length
        glRotatef(angle_degrees, rotation_axis[0], rotation_axis[1], rotation_axis[2])
    elif angle > np.pi/2:
        # Si los vectores son opuestos (paralelos pero en dirección contraria)
        glRotatef(180, 1, 0, 0)
    
    # Dibujar cilindro usando quadric
    quad = gluNewQuadric()
    gluQuadricNormals(quad, GLU_SMOOTH)
    gluCylinder(quad, radius, 0, length, 32, 32)
    
    if tapas:
        # Dibujar las tapas del cilindro
        # Tapa inferior (en el punto inicial)
        gluDisk(quad, 0, radius, 32, 1)
        
    
    gluDeleteQuadric(quad)

def draw_pyramid_2(radius, height, segments):
    glBegin(GL_TRIANGLE_FAN)
    glVertex3f(0,0,height)
    for i in range(segments + 1):
        theta = 2 * math.pi * i / segments
        x = radius * math.cos(theta)
        y = radius * math.sin(theta)

        glVertex3f(x,y,0)

def draw_arch(radius, start_angle, end_angle, segments):
    glBegin(GL_LINES)
    a = start_angle + (end_angle - start_angle)
    for i in range(segments + 1):
        angle = a * (i/segments)
        x = radius * math.cos(angle)
        y = radius * math.sin(angle)
        glVertex2f(x,y)
    glEnd()

def draw_arc(radius, start_angle, end_angle, segments):
    # Convertir ángulos de grados a radianes
    start_rad = math.radians(start_angle)
    end_rad = math.radians(end_angle)
    
    # Asegurarse de que el ángulo final sea mayor que el inicial
    if end_rad < start_rad:
        end_rad += 2 * math.pi
    
    # Calcular el incremento de ángulo por segmento
    angle_step = (end_rad - start_rad) / segments
    
    glBegin(GL_LINE_STRIP)
    for i in range(segments + 1):
        theta = start_rad + i * angle_step
        x = radius * math.cos(theta)
        y = radius * math.sin(theta)
        glVertex3f(x, y, 0.0)
    glEnd()

def draw_arc_from_points(p1, p2, p3, segments):
    # Calcular vectores
    a = np.array(p1)
    b = np.array(p2)
    c = np.array(p3)
    
    # Calcular el centro del círculo que pasa por los tres puntos
    ab = (a + b) / 2 # Puntos medios
    bc = (b + c) / 2
    ab_dir = np.array([b[1] - a[1], a[0] - b[0], 0]) # Direcciones perpendiculares
    bc_dir = np.array([c[1] - b[1], b[0] - c[0], 0])
    
    denominator = np.linalg.norm(np.cross(ab_dir, bc_dir))
    epsilon = 1e-9

    if np.isclose(denominator, 0, atol=1e-9):
        print("Perturbando puntos para evitar error de precisión.")
        c = c + np.array([epsilon, epsilon, 0])
        #raise ValueError("No se puede calcular el arco debido a errores de precisión.")
    else:
        t = np.cross(bc - ab, bc_dir) / denominator
        center = ab + t * ab_dir
    # Recalcula
    bc = (b + c) / 2
    bc_dir = np.array([c[1] - b[1], b[0] - c[0], 0])
    denominator = np.linalg.norm(np.cross(ab_dir, bc_dir))

    if np.isclose(denominator, 0):
        raise ValueError("Incluso después de la perturbación, no se pudo evitar la precisión flotante.")

    # Calcular el radio
    radius = np.linalg.norm(a - center)
    
    # Calcular ángulos inicial, medio y final
    start_angle = np.arctan2(a[1] - center[1], a[0] - center[0])
    mid_angle = np.arctan2(b[1] - center[1], b[0] - center[0])
    end_angle = np.arctan2(c[1] - center[1], c[0] - center[0])
    
    # Asegurar orden correcto de los ángulos
    # if (end_angle < start_angle):

    #    end_angle += 2 * np.pi
    # if (mid_angle < start_angle):
    #     mid_angle += 2 * np.pi
    
    # Dibujar el arco
    glBegin(GL_LINE_STRIP)
    angle_step = (end_angle - start_angle) / segments
    for i in range(segments + 1):
        theta = start_angle + i * angle_step
        x = center[0] + radius * math.cos(theta)
        y = center[1] + radius * math.sin(theta)
        z = center[2]
        glVertex3f(x, y, z)
    glEnd()

def draw_arc_between_points(p1, p2, p3, segments=36):
    """
    Dibuja un arco de circunferencia que pasa por tres puntos en 3D.
    Parámetros:
        p1, p2, p3: Puntos en 3D (x, y, z) que definen el arco.
        segments: Número de segmentos para aproximar el arco.
    """
    p1 = np.array(p1, dtype=np.float32)
    p2 = np.array(p2, dtype=np.float32)
    p3 = np.array(p3, dtype=np.float32)

    # Vectores en el plano
    v1 = p2 - p1
    v2 = p3 - p1

    # Calcular normal del plano
    normal = np.cross(v1, v2)
    norm = np.linalg.norm(normal)
    if norm == 0:
        return  # Puntos colineales
    normal /= norm

    # Sistema de coordenadas local
    u = v1 / np.linalg.norm(v1)
    v = np.cross(normal, u)
    v /= np.linalg.norm(v)

    # Proyección de puntos a 2D
    def project(point):
        vec = point - p1
        return np.dot(vec, u), np.dot(vec, v)

    p1_2d = project(p1)  # (0, 0)
    p2_2d = project(p2)
    p3_2d = project(p3)

    # Calcular circuncentro en 2D
    A = np.array([
        [2 * (p2_2d[0] - p1_2d[0]), 2 * (p2_2d[1] - p1_2d[1])],
        [2 * (p3_2d[0] - p1_2d[0]), 2 * (p3_2d[1] - p1_2d[1])]
    ])
    b = np.array([
        p2_2d[0]**2 + p2_2d[1]**2 - p1_2d[0]**2 - p1_2d[1]**2,
        p3_2d[0]**2 + p3_2d[1]**2 - p1_2d[0]**2 - p1_2d[1]**2
    ])
    try:
        cx, cy = np.linalg.solve(A, b)
    except np.linalg.LinAlgError:
        return  # Puntos colineales o mal condicionados

    # Radio del círculo
    radius = np.sqrt((cx - p1_2d[0])**2 + (cy - p1_2d[1])**2)

    # Convertir centro a 3D
    center_3d = p1 + cx * u + cy * v

    # Calcular ángulos de los puntos
    def angle_from_center(point):
        vec = point - center_3d
        x = np.dot(vec, u)
        y = np.dot(vec, v)
        return np.arctan2(y, x)

    theta1 = angle_from_center(p1)
    theta2 = angle_from_center(p2)
    theta3 = angle_from_center(p3)

    # Ajustar ángulos para asegurar continuidad
    if theta3 < theta1:
        theta3 += 2 * np.pi
    if theta2 < theta1:
        theta2 += 2 * np.pi

    # Generar ángulos intermedios
    theta_values = np.linspace(theta1, theta3, segments)

    # Dibujar el arco
    glLineWidth(2.0)
    glBegin(GL_LINE_STRIP)
    for theta in theta_values:
        x = cx + radius * np.cos(theta)
        y = cy + radius * np.sin(theta)
        point = center_3d + (x - cx) * u + (y - cy) * v
        glVertex3f(*point)
    glEnd()

def draw_arc_yz_swap(a, b, c, segments=100):
    """
    Dibuja un arco de circunferencia en 3D intercambiando el eje Y por el eje Z.
    Parámetros:
        a, b, c: Puntos en 3D (x, y, z) que definen el arco.
        segments: Número de segmentos para dibujar el arco.
    """
    import numpy as np
    from OpenGL.GL import glBegin, glEnd, glVertex3f, GL_LINE_STRIP

    # Intercambiar eje Y y Z
    a = np.array([a[0], a[2], a[1]])
    b = np.array([b[0], b[2], b[1]])
    c = np.array([c[0], c[2], c[1]])

    # Encontrar puntos medios
    ab = (a + b) / 2
    bc = (b + c) / 2

    # Direcciones perpendiculares a AB y BC
    ab_dir = np.array([b[1] - a[1], a[0] - b[0], 0])
    bc_dir = np.array([c[1] - b[1], b[0] - c[0], 0])

    # Verificación para evitar divisiones entre cero
    denominator = np.cross(ab_dir, bc_dir)
    if np.all(np.isclose(denominator, 0, atol=1e-9)):
        raise ValueError("Los puntos están alineados o el producto cruzado es muy pequeño.")

    # Encontrar el centro
    t = np.cross(bc - ab, bc_dir) / denominator
    center = ab + t * ab_dir

    # Calcular el radio y los vectores de referencia
    radius = np.linalg.norm(a - center)
    start_vector = (a - center) / radius
    end_vector = (c - center) / radius

    # Encontrar el ángulo entre los vectores
    angle = np.arccos(np.clip(np.dot(start_vector, end_vector), -1.0, 1.0))
    angle_step = angle / segments

    # Dibujar el arco
    glBegin(GL_LINE_STRIP)
    for i in range(segments + 1):
        theta = i * angle_step
        point = center + (start_vector * np.cos(theta) + np.cross([0, 0, 1], start_vector) * np.sin(theta)) * radius
        glVertex3f(point[0], point[2], point[1])  # Volver a intercambiar Y y Z
    glEnd()

def perturbar_puntos(a,b,c, pert_points):
    ab = (a + b) / 2 # Puntos medios
    bc = (b + c) / 2
    ab_dir = np.array([b[1] - a[1], a[0] - b[0], 0]) # Direcciones perpendiculares
    bc_dir = np.array([c[1] - b[1], b[0] - c[0], 0])
    denominator = np.linalg.norm(np.cross(ab_dir, bc_dir))

    if np.isclose(denominator, 0, atol=1e-9):
        print("Perturbando puntos para evitar error de precisión.")
        epsilon = 1e-9
        c = c + np.array([epsilon, epsilon, 0])
        #raise ValueError("No se puede calcular el arco debido a errores de precisión.")
    else:
        t = np.cross(bc - ab, bc_dir) / denominator
        center = ab + t * ab_dir
    return t, center

def draw_cylinder_(p1, p2, radius=0.1, tapas=True):
    """
    Dibuja un cilindro entre dos puntos en el espacio 3D
    
    Args:
        p1: Punto inicial (x, y, z) como tupla o lista
        p2: Punto final (x, y, z) como tupla o lista
        color: Color RGB como tupla o lista [r, g, b]
        radius: Radio del cilindro (default=0.1)
    """
    # Convertir puntos a arrays de numpy
    p1 = np.array(p1, dtype=float)
    p2 = np.array(p2, dtype=float)
    
    # Calcular el vector dirección y la longitud del cilindro
    direction = p2 - p1
    length = np.linalg.norm(direction)
    
    # Si los puntos son iguales, no dibujar nada
    if length < 1e-6:
        return
    
    # Normalizar el vector dirección
    direction = direction / length
    
    # El cilindro en GLU se dibuja a lo largo del eje Z positivo
    # Necesitamos calcular el eje de rotación y el ángulo
    z_axis = np.array([0.0, 0.0, 1.0])
    
    # Calcular el eje de rotación (producto cruz)
    rotation_axis = np.cross(z_axis, direction)
    rotation_axis_length = np.linalg.norm(rotation_axis)
    
    # Calcular el ángulo de rotación (producto punto)
    angle = np.arccos(np.clip(np.dot(z_axis, direction), -1.0, 1.0))
    angle_degrees = np.degrees(angle)
    
    
    
    # Trasladar al punto inicial
    glTranslatef(p1[0], p1[1], p1[2])
    
    # Rotar si es necesario (cuando los vectores no son paralelos)
    if rotation_axis_length > 1e-6:
        rotation_axis = rotation_axis / rotation_axis_length
        glRotatef(angle_degrees, rotation_axis[0], rotation_axis[1], rotation_axis[2])
    elif angle > np.pi/2:
        # Si los vectores son opuestos (paralelos pero en dirección contraria)
        glRotatef(180, 1, 0, 0)
    
    # Dibujar cilindro usando quadric
    quad = gluNewQuadric()
    gluQuadricNormals(quad, GLU_SMOOTH)
    gluCylinder(quad, radius, radius, length, 32, 32)
    
    if tapas:
        # Dibujar las tapas del cilindro
        # Tapa inferior (en el punto inicial)
        gluDisk(quad, 0, radius, 32, 1)
        
        # Tapa superior (en el punto final)
        glTranslatef(0, 0, length)
        gluDisk(quad, 0, radius, 32, 1)
    
    gluDeleteQuadric(quad) 

def draw_cylinder(pi, pf, radius, segments=40, tapas = True):
    pi = np.array(pi)
    pf = np.array(pf)
    fact_x = (pf[0] - pi[0])/segments
    fact_z = (pf[2] - pi[2])/segments

    glBegin(GL_QUAD_STRIP)
    dist_x = 0
    dist_z = 0
    for i in range(segments + 1):
        theta = i * (2 * math.pi / segments)
        xi = pi[0] + radius * math.cos(theta)
        zi = pi[2] + radius * math.sin(theta)
        xf = pf[0] + radius * math.cos(theta)
        zf = pf[2] + radius * math.sin(theta)
        glVertex3f(xi,pi[1],zi)
        glVertex3f(xf,pf[1],zf)
        dist_x += fact_x
        dist_z += fact_z

    glEnd()
    if tapas:
        draw_circle(radius, segments, [pi[0],pi[2]], pi[1])
        draw_circle(radius, segments, [pi[0],pi[2]], pf[1])


def draw_axis(length=50.0):
    """Método que dibuja líneas de referencia para la escena"""
    glLineWidth(3)
    set_color([255,0,0,255], 12)
    glBegin(GL_LINES)
    glVertex3f(0.0, 0.0, 0.0)
    glVertex3f(length, 0.0, 0.0)
    glEnd()

    set_color([0,255,0,255], 12)
    glBegin(GL_LINES)
    glVertex3f(0.0, 0.0, 0.0)
    glVertex3f(0.0, length, 0.0)
    glEnd()

    set_color([0,0,255,255], 12)
    glBegin(GL_LINES)
    glVertex3f(0.0, 0.0, 0.0)
    glVertex3f(0.0, 0.0, length)
    glEnd()

def draw_plane(length=50.0):
    """Método que dibuja los ejes del plano"""
    glLineWidth(3)
    set_color([255,0,0,255], 12)
    glBegin(GL_LINES)
    glVertex3f(-length, 0.0, 0.0)
    glVertex3f(length, 0.0, 0.0)
    glEnd()

    set_color([0,255,0,255], 12)
    glBegin(GL_LINES)
    glVertex3f(0.0, -length, 0.0)
    glVertex3f(0.0, length, 0.0)
    glEnd()

    set_color([0,0,255,255], 12)
    glBegin(GL_LINES)
    glVertex3f(0.0, 0.0, -length)
    glVertex3f(0.0, 0.0, length)
    glEnd()

def draw_cube():
    glBegin(GL_QUADS)
    #Cara frontal
    glVertex3f(-1.0,-1.0,1.0)
    glVertex3f(1.0,-1.0,1.0)
    glVertex3f(-1.0,1.0,1.0)
    glVertex3f(1.0,1.0,1.0)

    #Cara trasera
    glVertex3f(-1.0,-1.0,-1.0)
    glVertex3f(1.0,-1.0,-1.0)
    glVertex3f(1.0,1.0,-1.0)
    glVertex3f(-1.0,1.0,-1.0)

    #Cara lateral 1
    glVertex3f(1.0,-1.0,-1.0)
    glVertex3f(1.0,-1.0,1.0)
    glVertex3f(1.0,-1.0,-1.0)
    glVertex3f(-1.0,-1.0,-1.0)

    #Cara lateral 2
    glVertex3f(-1.0,1.0,1.0)
    glVertex3f(1.0,1.0,1.0)
    glVertex3f(1.0,1.0,-1.0)
    #Cara lateral 3

    glVertex3f(1.0,1.0,-1.0)
    glVertex3f(-1.0,1.0,1.0)
    glVertex3f(-1.0,1.0,-1.0)
    glVertex3f(-1.0,-1.0,-1.0)
    
    #Cara lateral 4
    glVertex3f(1.0,-1.0,1.0)
    glVertex3f(1.0,1.0,1.0)
    glVertex3f(1.0,1.0,-1.0)
    glVertex3f(1.0,-1.0,-1.0)
    glEnd()

def draw_circle(radius=1.0, segments=40, center=[0.0,0.0], y=0.0):
    """Dibuja un círculo sólido usando GL_TRIANGLE_FAN."""
    glBegin(GL_TRIANGLE_FAN)
    glVertex3f(center[0],y,center[1])  # Centro del círculo
    for i in range(segments + 1):  # +1 para cerrar el círculo
        angle = 2.0 * math.pi * i / segments
        x = radius * math.cos(angle)
        z = radius * math.sin(angle)
        glVertex3f(x+center[0], y,z+center[1])
    glEnd()

def draw_line(pi, pf):
    """Dibuja una línea dados dos puntos"""
    glLineWidth(2.0)
    glBegin(GL_LINES)
    glVertex3f(pi[0],pi[1],pi[2])
    glVertex3f(pf[0],pf[1],pf[2])
    glEnd()

def draw_prism(first_rect:list, second_rect:list, plane="yz", color=(255,255,255)):
    """
        Método que dibuja un prisma dados dos rectángulos.
        El parámetro init_point, indica sobre qué punto se iniciará a dibujar el prisma, pues 
        esto hará que se vea de distinta forma según el último punto (pf).
    """
    # Se establece el color
    glColor3f(*format_color(color))

    # Se dibujan ambos rectángulos
    rects = (first_rect,second_rect)
    for rect in rects:
        glBegin(GL_QUADS)   
        for p in rect:
            glVertex3f(p[0],p[1],p[2])
        glEnd()
    
    if plane == "yz":
        for i in range(0,4):
            if i != 3:
                p1,p2 = first_rect[i], first_rect[i+1]
                p3,p4 = second_rect[i+1], second_rect[i]
            else:
                p1,p2 = first_rect[0], first_rect[3]
                p3,p4 = second_rect[3], second_rect[0]
            draw_quad(p1,p2,p3,p4)

    elif plane == "xz":
        for i in range(0,4):
            if i != 3:
                p1, p2 = first_rect[i], first_rect[i+1]
                p3, p4 = second_rect[i], second_rect[i+1]
            else:
                p1, p2 = first_rect[i], first_rect[0]
                p3, p4 = second_rect[i], second_rect[0]
            draw_quad(p1,p2,p3,p4)


def dibujar_prisma(base, tapa, color):
    """
    Dibuja un prisma orientado en cualquier plano 3D.
    
    Args:
        base: tuple con 4 puntos (x, y, z) que forman el cuadrilátero de la base
              Ejemplo: ((x1,y1,z1), (x2,y2,z2), (x3,y3,z3), (x4,y4,z4))
        tapa: tuple con 4 puntos (x, y, z) que forman el cuadrilátero de la tapa
              Ejemplo: ((x5,y5,z5), (x6,y6,z6), (x7,y7,z7), (x8,y8,z8))
    
    Los puntos deben estar ordenados en sentido antihorario cuando se miran desde fuera.
    """
    # Dibujar la base (cuadrilátero inferior)
    glBegin(GL_QUADS)
    glColor3f(*format_color(color))  # Rojo para la base
    for punto in base:
        glVertex3f(punto[0], punto[1], punto[2])
    glEnd()
    
    # Dibujar la tapa (cuadrilátero superior)
    glBegin(GL_QUADS)
    
    for punto in tapa:
        glVertex3f(punto[0], punto[1], punto[2])
    glEnd()
    
    # Dibujar las 4 caras laterales
    
    for i in range(4):
        glBegin(GL_QUADS)
        # Cada cara lateral conecta un lado de la base con el correspondiente de la tapa
        # Puntos en orden: base[i], base[i+1], tapa[i+1], tapa[i]
        glVertex3f(base[i][0], base[i][1], base[i][2])
        glVertex3f(base[(i+1)%4][0], base[(i+1)%4][1], base[(i+1)%4][2])
        glVertex3f(tapa[(i+1)%4][0], tapa[(i+1)%4][1], tapa[(i+1)%4][2])
        glVertex3f(tapa[i][0], tapa[i][1], tapa[i][2])
        glEnd()

def draw_quad(p1,p2,p3,p4):
    glBegin(GL_QUADS)
    glVertex3f(p1[0],p1[1],p1[2])
    glVertex3f(p2[0],p2[1],p2[2])
    glVertex3f(p3[0],p3[1],p3[2])
    glVertex3f(p4[0],p4[1],p4[2])
    glEnd()