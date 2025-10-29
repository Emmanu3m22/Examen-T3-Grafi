import os

path = os.path.join(os.path.dirname(__file__),"puntosBill.txt")
pathRes = os.path.join(os.path.dirname(__file__),"resPuntos.txt")

def method1():
    with open(path,'r+') as file:
        lines = file.readlines()
        nva_list = []
        for txt in lines:
            nvo_txt = ''
            for c in txt:
                if c not in "{}_":
                    if c in "(":
                        nvo_txt += "["
                    elif c in ")":
                        nvo_txt += "]"
                    else:
                        nvo_txt += c
            nva_list.append(nvo_txt)
        file.writelines(nva_list)

        const_list = []
        const_str = ''
        zpassed = False
        cont = 0
        for txt in nva_list:
            const_str = ''
            cont = 0
            for c in txt:
                if c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
                    const_str += c
                    
                elif c in "1234567890" and const_str != '' and cont <2:
                    const_str += c
                    if cont == 1:
                        const_str += ','
                    cont +=1
            const_list.append(const_str)

        file.writelines(const_list)
        # with open('constantes.txt','w') as f:
        #     const_list = []
        #     const_str = ''
        #     for point in nva_list:
        #         const_str = ''
        #         for c in txt:
        #             if c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        #                 const_str += c
        #             elif c in "1234567890" and const_str != '':
        #                 const_str += c + ','
        #                 break
        #         const_list.append(const_str)
        #     f.writelines(const_list)
        #     f.close()    
        file.close()

def method2():
    with open(path,'r+') as file:
        lines = file.readlines()
        bandM =False
        for i in range(1,12):
            newLine=""  
            for line in lines:
                for c in line:
                    if c == "m":
                        newLine += c
                        bandM=True
                    elif bandM == True:
                        newLine += str(i)
                        bandM=False
                    else:
                        newLine+=c
            file.write(newLine)

def method3():
    with open(path,'r+') as file:
        lines = file.readlines()
        nvo_txt = "{"
        for txt in lines:
            letra = ""
            flagFirstChar = True
            for c in txt:
                if flagFirstChar:
                    nvo_txt += "\""
                    flagFirstChar = False
                if c in "=":
                    nvo_txt +=  "\": " + letra + ", "
                    break
                if c not in "{}_":
                    letra += c
                    nvo_txt +=  c
                
        nvo_txt += "}"
        with open(pathRes, "r+") as fileRes:
            fileRes.write(nvo_txt)
            fileRes.close()

        file.close()

def formatPoints(originPath, destinyPath):
    """Formatea texto con puntos copiados directamente de gemini"""
    path1 = os.path.join(os.path.dirname(__file__),originPath)
    path2 = os.path.join(os.path.dirname(__file__),destinyPath)
    with open(path1,'r+') as file:
        text_list = []
        lines = file.readlines()
    
        for txt in lines:
            if txt == "\n":
                 pass
            elif txt == "    Consulta exitosa\n":
                pass
            else:
                nva_linea = ""
                spacesCount = 0
                for c in txt:
                    if c == ' ':
                        spacesCount += 1
                        if spacesCount < 3:
                            nva_linea += c
                        else:
                            spacesCount = 0
                    else:
                        if c != '\n':
                            nva_linea += c
                    if c == ']':
                        nva_linea += '\n'
                print(nva_linea)
                text_list.append(nva_linea)
        with open(path2,'r+') as destinyFile:
            destinyFile.writelines(text_list)
            destinyFile.close()
        file.close()
def createDictionary(originFile, destinyFile):
    path1 = os.path.join(os.path.dirname(__file__),originFile)
    path2 = os.path.join(os.path.dirname(__file__),destinyFile)
    with open(path1,'r+') as file:
        lines = file.readlines()
        nvo_txt = "{"
        for txt in lines:
            nombreVariable = ""
            for c in txt:
                if c in "1234567890ABCDEFGHIJKLMNOPQRSTUVWXYZ":
                    nombreVariable += c
                elif c == ' ':
                    nvo_txt += "\"" + nombreVariable + "\"" + ": " + nombreVariable + ', ' 
                    break
        nvo_txt += "}"
        with open(path2, "r+") as fileRes:
            fileRes.write(nvo_txt)
            fileRes.close()

        file.close()
formatPoints("ptsgemini.txt","resPuntos.txt")
# createDictionary("resPuntos.txt","resDiccionario.txt")

