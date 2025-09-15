#Bibliotecas utilizadas
from math import atan,cos,sin,sqrt
import matplotlib.pyplot as plt
from tkinter import *

#Realizando a leitura do arquivo A.txt

arquivo = open("trajetoriaBola.txt","r")
read = arquivo.readlines()
arquivo.close()

#Variaveis utilizadas

dist = -1
velocidade = 0
veloxBola = 0
veloyBola = 0
aceleracao = 0.28
acelxBola = 0
acelyBola = 0
teta = 0
vX = 0
vY = 0
xRobo = 0
yRobo = 0

#Listas utilizadas

trajetoria = []
xB = []
yB = []
xR = []
yR = []
velX = []
velY = []
acelX = []
acelY = []
velocidadexB = []
velocidadeyB = []
aceleracaoxB = []
aceleracaoyB = []
t = []
d = []

#Elementos da interface

def open(trajetoria):
    class Application:
        def __init__(self, master=None):
            root.title("Projeto Ora Bolas")
            self.widget1 = Frame(master)
            self.fontePadrao = ("Arial", "12")
            self.primeiroContainer = Frame(master)
            self.primeiroContainer["pady"] = 10
            self.primeiroContainer.pack()

            self.segundoContainer = Frame(master)
            self.segundoContainer["padx"] = 20
            self.segundoContainer.pack()

            self.terceiroContainer = Frame(master)
            self.terceiroContainer["padx"] = 20
            self.terceiroContainer.pack()

            self.quartoContainer = Frame(master)
            self.quartoContainer["pady"] = 20
            self.quartoContainer.pack()

            self.titulo = Label(self.primeiroContainer, text="Coordenadas do Robô")
            self.titulo["font"] = ("Times New Roman", "16", "bold")
            self.titulo.pack()

            self.robox = Label(self.segundoContainer,text="Eixo X", font=self.fontePadrao)
            self.robox.pack(side=LEFT)

            self.rx = Entry(self.segundoContainer)
            self.rx["width"] = 30
            self.rx["font"] = self.fontePadrao
            self.rx.pack(side=LEFT)

            self.roboy = Label(self.terceiroContainer, text="Eixo Y", font=self.fontePadrao)
            self.roboy.pack(side=LEFT)

            self.ry = Entry(self.terceiroContainer)
            self.ry["width"] = 30
            self.ry["font"] = self.fontePadrao
            self.ry.pack(side=LEFT)

            self.interceptar = Button(self.quartoContainer)
            self.interceptar["text"] = "Interceptar"
            self.interceptar["font"] = ("Times New Roman", "12")
            self.interceptar["width"] = 12
            self.interceptar["command"] = self.intercepta
            self.interceptar.pack()

            self.mensagem = Label(self.quartoContainer, text="", font=self.fontePadrao)
            self.mensagem.pack()

        def menu1(self):
            plt.xlim(0, 9)
            plt.ylim(0, 6)
            plt.plot(xB,yB,label ='Bola',color='red')
            plt.plot(xR,yR,label ='Robo',color='blue')
            plt.xlabel('X')
            plt.ylabel('Y')
            plt.title('Grafico Robo-Bola')
            plt.legend()
            plt.show()
        def menu2(self):

            fig = plt.figure()
            fig.subplots_adjust(top=0.8)

            ax1 = fig.add_axes([0.1, 0.57, 0.8, 0.33])
            ax1.set_xlabel('Tempo')
            ax1.set_ylabel('X-Robo/X-Bola')
            ax1.set_title('Grafico X-Tempo')
            ax1.plot(t,xR,color='blue')
            ax1.plot(t,xB,color='red')

            ax2 = fig.add_axes([0.1, 0.1, 0.8, 0.33])
            ax2.set_xlabel('Tempo')
            ax2.set_ylabel('Y-Robo/Y-Bola')
            ax2.set_title('Grafico Y-Tempo')
            ax2.plot(t,yR,color='blue')
            ax2.plot(t,yB,color='red')

            plt.show()      
        def menu3(self):
            fig = plt.figure()
            fig.subplots_adjust(top=0.8)

            ax1 = fig.add_axes([0.1, 0.55, 0.35, 0.3])
            ax1.set_xlabel('Tempo')
            ax1.set_ylabel('VelocidadeX-Robo')
            ax1.set_title('Grafico VelocidadeX-Tempo-Robo')
            ax1.plot(t,velX,color='green')

            ax2 = fig.add_axes([0.6, 0.55, 0.35, 0.3])
            ax2.set_xlabel('Tempo')
            ax2.set_ylabel('Velocidade Y-Robo')
            ax2.set_title('Grafico Velocidade Y-Tempo-Robo')
            ax2.plot(t,velY,color='red')

            ax3 = fig.add_axes([0.1, 0.1, 0.35, 0.3])
            ax3.set_xlabel('Tempo')
            ax3.set_ylabel('VelocidadeX-Bola')
            ax3.set_title('Grafico VelocidadeX-Tempo-Bola')
            ax3.plot(t,velocidadexB,color='blue')

            ax4 = fig.add_axes([0.6, 0.1, 0.35, 0.3])
            ax4.set_xlabel('Tempo')
            ax4.set_ylabel('Velocidadey-Bola')
            ax4.set_title('Grafico VelocidadeY-Tempo-Bola')
            ax4.plot(t,velocidadeyB,color='orange')

            plt.show()
        def menu4(self):

            fig = plt.figure()
            fig.subplots_adjust(top=0.8)

            ax1 = fig.add_axes([0.1, 0.55, 0.35, 0.3])
            ax1.set_xlabel('Tempo')
            ax1.set_ylabel('Aceleração X-Robo')
            ax1.set_title('Grafico Aceleração X-Tempo-Robo')
            ax1.plot(t,acelX,color='green')

            ax2 = fig.add_axes([0.6, 0.55, 0.35, 0.3])
            ax2.set_xlabel('Tempo')
            ax2.set_ylabel('Aceleração Y-Robo')
            ax2.set_title('Grafico Aceleração Y-Tempo-Robo')
            ax2.plot(t,acelY,color='red')

            ax3 = fig.add_axes([0.1, 0.1, 0.35, 0.3])
            ax3.set_xlabel('Tempo')
            ax3.set_ylabel('Aceleração X-Bola')
            ax3.set_title('Grafico Aceleração X-Tempo-Bola')
            ax3.plot(t,aceleracaoxB,color='blue')

            ax4 = fig.add_axes([0.6, 0.1, 0.35, 0.3])
            ax4.set_xlabel('Tempo')
            ax4.set_ylabel('Aceleração Y-Bola')
            ax4.set_title('Grafico Aceleração Y-Tempo-Bola')
            ax4.plot(t,aceleracaoyB,color='orange')

            plt.show()
        def menu5(self):

            plt.plot(t,d,label ='Distancia',color='brown')
            plt.xlabel('T')
            plt.ylabel('D')
            plt.title('Grafico Distancia-Tempo')
            plt.legend()
            plt.show()   

        def intercepta(self,  master=None):
            xRobo = float(self.rx.get())
            yRobo = float(self.ry.get())
            #Variaveis
            dist = -1
            velocidade = 0
            veloxBola = 0
            veloyBola = 0
            aceleracao = 0.28
            acelxBola = 0
            vX = 0
            vY = 0

            xBolaA = 0
            yBolaA = 0
            vxA = 0
            vyA = 0

            for i in trajetoria:
                for j in trajetoria:
                    if trajetoria.index(j) == trajetoria.index(i) - 1:
                        xBolaA = float(j[1])
                        yBolaA = float(j[2])

                xBola = float(i[1])
                yBola = float(i[2])
                tempo = float(i[0])
                dist = sqrt((xBola - xRobo)**2 + (yBola - yRobo)**2)

                if dist <= 0.20:
                    if velocidade > 0:
                        if dist > 0.05:
                            velocidade -= 0.025
                            xRobo,yRobo,vX,vY,aX,aY = movimentoRobo(velocidade,xRobo,yRobo,xBola,yBola,tempo)
                            veloxBola,veloyBola,acelxBola,acelyBola,vxA,vyA = velocidadeAcelBola(tempo,xBola,yBola,xBolaA,yBolaA,vxA,vyA)

                            d.append(dist)
                            xR.append(xRobo)
                            yR.append(yRobo)
                            xB.append(xBola)
                            yB.append(yBola) 
                            velocidadexB.append(veloxBola
                        )
                            velocidadeyB.append(veloyBola)
                            aceleracaoxB.append(acelxBola)
                            aceleracaoyB.append(acelyBola)
                            velX.append(vX)
                            velY.append(vY)
                            acelX.append(aX)
                            acelY.append(aY)
                            t.append(tempo)
                        else:
                            d.append(dist)
                            velX.append(vX)
                            velY.append(vY)
                            acelX.append(aX)
                            acelY.append(aY)
                            velocidadexB.append(veloxBola
                        )
                            velocidadeyB.append(veloyBola)
                            aceleracaoxB.append(acelxBola)
                            aceleracaoyB.append(acelyBola)
                            xB.append(xBola)
                            yB.append(yBola)
                            xR.append(xRobo)
                            yR.append(yRobo)
                            t.append(tempo)
                            break
                    
                else:
                    if velocidade < 2.3:
                        velocidade = (aceleracao*((tempo)**2))/2

                    xRobo,yRobo,vX,vY,aX,aY = movimentoRobo(velocidade,xRobo,yRobo,xBola,yBola,tempo)
                    veloxBola,veloyBola,acelxBola,acelyBola,vxA,vyA = velocidadeAcelBola(tempo,xBola,yBola,xBolaA,yBolaA,vxA,vyA)
                    d.append(dist)
                    velX.append(vX)
                    velY.append(vY)
                    acelX.append(aX)
                    acelY.append(aY)
                    velocidadexB.append(veloxBola
                )
                    velocidadeyB.append(veloyBola)
                    aceleracaoxB.append(acelxBola)
                    aceleracaoyB.append(acelyBola)
                    xB.append(xBola)
                    yB.append(yBola)   
                    xR.append(xRobo)
                    yR.append(yRobo)
                    t.append(tempo)

            self.mensagem["text"] = ""
            self.fontePadrao = ("Times New Roman", "12")
            self.quintoContainer = Frame(master)
            self.quintoContainer["pady"] = 10
            self.quintoContainer.pack()

            self.fontePadrao = ("Times New Roman", "12")
            self.sextoContainer = Frame(master)
            self.sextoContainer["pady"] = 10
            self.sextoContainer.pack()

            self.fontePadrao = ("Times New Roman", "12")
            self.setimoContainer = Frame(master)
            self.setimoContainer["pady"] = 10
            self.setimoContainer.pack()

            self.fontePadrao = ("Times New Roman", "12")
            self.oitavoContainer = Frame(master)
            self.oitavoContainer["pady"] = 10
            self.oitavoContainer.pack()

            self.fontePadrao = ("Times New Roman", "12")
            self.nonoContainer = Frame(master)
            self.nonoContainer["pady"] = 10
            self.nonoContainer.pack()

            self.fontePadrao = ("Times New Roman", "12")
            self.decimoContainer = Frame(master)
            self.decimoContainer["pady"] = 10
            self.decimoContainer.pack()

            self.gvb = Button(self.quintoContainer)
            self.gvb["text"] = "Grafico Robo-Bola"
            self.gvb["font"] = ("Times New Roman", "12")
            self.gvb["width"] = 20
            self.gvb["command"] = self.menu1  #xR,yR,xB,yB
            self.gvb.pack()

            self.gcrb = Button(self.sextoContainer)
            self.gcrb["text"] = "Grafico coordenadas Robo-Bola"
            self.gcrb["font"] = ("Times New Roman", "12")
            self.gcrb["width"] = 27
            self.gcrb["command"] = self.menu2
            self.gcrb.pack()

            self.gv = Button(self.setimoContainer)
            self.gv["text"] = "Grafico Velocidade"
            self.gv["font"] = ("Times New Roman", "12")
            self.gv["width"] = 20
            self.gv["command"] = self.menu3
            self.gv.pack()

            self.ga = Button(self.oitavoContainer)
            self.ga["text"] = "Grafico Aceleração"
            self.ga["font"] = ("Times New Roman", "12")
            self.ga["width"] = 20
            self.ga["command"] = self.menu4
            self.ga.pack()

            self.gd = Button(self.nonoContainer)
            self.gd["text"] = "Grafico Distancia"
            self.gd["font"] = ("Times New Roman", "12")
            self.gd["width"] = 20
            self.gd["command"] = self.menu5
            self.gd.pack()

    root = Tk()
    root.geometry("500x500+450+150")
    Application(root)
    root.mainloop()

def encontraAngulo(xRobo,yRobo,xBola,yBola):
    #devolve angulo da tangente em
    xTotal = 0
    yTotal = 0
    tangente = 0
    if xRobo > xBola:
        xTotal = xRobo - xBola 
    else:
        xTotal = xBola - xRobo 
    if yRobo > yBola:
        yTotal = yRobo - yBola 
    else:
        yTotal = yBola - yRobo
    tangente = yTotal / xTotal

    return atan(tangente)

def movimentoRobo(velocidade,xRobo,yRobo,xBola,yBola,tempo):
    vX = 0
    vY = 0
    aX = 0
    aY = 0
    if xRobo != xBola and yRobo == yBola:
    # para quando só x se move
        if xRobo < xBola:
            if xRobo < 9:
                xRobo -= velocidade
            else:
                xRobo = 9
        elif xRobo > xBola:
            if xRobo > 0: 
                xRobo += velocidade
            else:
                xRobo = 0 
    elif yRobo != yBola and xRobo == xBola:
        if yRobo < yBola:
            if yRobo < 6:
                yRobo -= velocidade
            else:
                yRobo = 6
        elif yRobo > yBola:
            if yRobo > 0:
                yRobo += velocidade
            else:
                yRobo = 0 

    if xRobo != xBola and yRobo != yBola:
        teta = encontraAngulo(xRobo,yRobo,xBola,yBola)
        vX = cos(teta) * velocidade
        vY = sin(teta) * velocidade
        aX = cos(teta) * (aceleracao * tempo)
        aY = sin(teta) * (aceleracao * tempo)
        if xRobo > xBola:
            if xRobo > 0:
                xRobo -= vX
            else:
                xRobo = 0
        else:
            if xRobo < 9:
                xRobo += vX
            else:
                xRobo = 9
        if yRobo > yBola:
            if yRobo > 0:
                yRobo -= vY
            else:
                yRobo = 0
        else:
            if yRobo < 6:
                yRobo += vY
            else:
                yRobo = 6
    
    return xRobo,yRobo,vX,vY,aX,aY

def velocidadeAcelBola(tempo,xBola,yBola,xBolaA,yBolaA,vxA,vyA):

    velxB = 0
    velyB = 0
    acelxB = 0
    acelyB = 0

    if tempo == 0:
        velxB = 0.01/0.02
        velyB = 0.01599/0.02
        acelxB = 0
        acelyB = 0
    else:
        velxB = (xBola - xBolaA)/0.02
        velyB = (yBola - yBolaA)/0.02

        acelxB = -(((xBola - xBolaA) - (vxA * tempo)) * 2)*tempo**2
        acelyB = (((yBola - yBolaA) - (vyA * tempo)) * 2)*tempo**2

    return velxB,velyB,acelxB,acelyB,velxB,velyB

for i in read:
    #For para ler a trajetória
    i = i.replace("\n","")
    i = i.split()
    trajetoria.append(i)

open(trajetoria)