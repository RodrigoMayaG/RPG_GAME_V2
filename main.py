import random
import time


class Personaje:
    

    def __init__(self, nombre, descripcion, vida = 20, escudo = 20):
        self.nombre = nombre
        self.descripcion = descripcion
        self.vida = vida
        self.escudo_activado = False
        self.escudo = escudo
        self.defendiendo = False

    def __str__(self):
        return f'{self.nombre} - {self.descripcion} - vida: {self.vida} - escudo {self.escudo}'

    def ataque (self, objetivo):
        daño = random.randint(3,6)  
        print(f'{self.nombre} ataca a {objetivo.nombre} causando {daño} de daño')
        objetivo.recibir_daño(daño)
    
    def recibir_daño(self, daño):
        print(f"{self.nombre} recibe un ataque de {daño} de daño!")

        if self.defendiendo:
            daño_reducido = max(1, daño - self.escudo // 5)
            print(f"{self.nombre} se defiende y reduce el daño de {daño} a {daño_reducido}")
            daño = daño_reducido
            self.defendiendo = False
            time.sleep(1)

        if self.escudo_activado and self.escudo > 0:
            if daño <= self.escudo:
                self.escudo -= daño
                print(f"{self.nombre} absorbe {daño} con el escudo. Escudo restante: {self.escudo}")
                daño = 0
            else:
                daño_sobrante = daño - self.escudo
                print(f"{self.nombre} absorbe {self.escudo} con el escudo y le quedan {daño_sobrante} de daño a la vida")
                self.escudo = 0
                self.escudo_activado = False
                daño = daño_sobrante
        time.sleep(1)

        if daño > 0:
            self.vida -= daño
            print(f"{self.nombre} recibe {daño} de daño a la vida - vida actual: {self.vida}")
    
        if self.vida <= 0:
            print(f"{self.nombre} ha sido derrotado!!")

        
    
    def defensa (self, objetivo = None):
        self.defendiendo = True
        print(f'{self.nombre} decide defenderse este turno!!')
    
    def ataque_especial(self, objetivo):
        print(f'{self.nombre} no cuenta con ataque especial, realiza ataque basico')
        time.sleep(2)
        self.ataque(objetivo)
    
    def activar_escudo(self):
        if self.escudo_activado:
            print(f'{self.nombre} ya tiene el escudo activado')
        elif self.escudo <= 0:
            print(f'El escudo de {self.nombre} esta destruido y no podra usarlo mas')
        else:
            self.escudo_activado = True
            print(f'{self.nombre} activa su escudo! ({self.escudo} de resistencia)')

    def decision(self, objetivo):
        numero = random.randint(1,100)

        if self.vida <=6:
            if numero >= 50:
                self.defensa(objetivo)
            elif numero >=40:
                self.activar_escudo()
            else:
                self.ataque(objetivo)
        if self.vida >= 6:
            if numero <= 20:
                self.ataque_especial(objetivo)
            elif numero > 20 and numero <= 80:
                self.ataque(objetivo)
            elif numero > 50:
                self.defensa(objetivo)
            elif numero>80:
                self.activar_escudo()
    


class Guerrero(Personaje):
    def __init__(self, nombre, descripcion, vida=15, escudo=20):
        super().__init__(nombre, descripcion, vida, escudo)
    
    def ataque(self, objetivo):
        daño = random.randint(3,6)
        print(f'{self.nombre} ataca a {objetivo.nombre} causando {daño} de daño')
        objetivo.recibir_daño(daño)
        time.sleep(2)

    def ataque_especial (self, objetivo):
        daño = random.randint(8,12)
        print(f'{self.nombre} usa ataque especial ESPADA INFERNAL generando {daño} de daño')
        objetivo.recibir_daño(daño)
    
    def recibir_daño(self, daño):
        return super().recibir_daño(daño)

class Mago (Personaje):
    def __init__(self, nombre, descripcion, vida=15, escudo=10):
        super().__init__(nombre, descripcion, vida, escudo)
    
    def ataque(self, objetivo):
        daño = random.randint(3,6)
        print(f'{self.nombre} ataca a {objetivo.nombre} causando {daño} de daño')
        time.sleep(2)
        objetivo.recibir_daño(daño)
    
    def defensa(self, objetivo= None):
        self.defendiendo = True
        if objetivo is not None:
            daño = random.randint(2,4)
            print(f'{self.nombre} activa un ESCUDO ARCANO y lanza una ONDA DE FUEGO de {daño} de daño!')
            time.sleep(2)
            self.activar_escudo()
            objetivo.recibir_daño(daño)
        else:
            print(f'{self.nombre} se defiende este turno!!')

class Ogro(Personaje):

    def __init__(self, nombre, descripcion, vida=20, escudo=10):
        super().__init__(nombre, descripcion, vida, escudo)
    
    def ataque(self, objetivo):
        return super().ataque(objetivo)

    def ataque_especial (self, objetivo):
        daño = random.randint(3,7)
        print(f'{self.nombre} ruge de furia y usa BASTO V-o {daño} de daño')
        time.sleep(2)
        objetivo.recibir_daño(daño)
        if self.vida <= 8:
            self.vida += 3
            print(f'{self.nombre} recupera 3 puntos de vida robados del rival!!')
    
    def recibir_daño(self, daño):
        return super().recibir_daño(daño)
        

mago = Mago('Mago', 'Un hechicero con un ataque fuera de lo comun')
ogro = Ogro('Ogro', 'Un ogro fuera de lo comun con un mazo enorme')
guerrero = Guerrero('Guerrero','Un guerrero que moriria por su reino')


heroes = {
    'mago': mago,
    'ogro': ogro,
    'guerrero': guerrero
}

print('Bienvenido a RPG GAME GOGA!!')
print('Seleccione un heroe para ingresar a la batalla!!! ')
time.sleep(1)
print(f'{mago}')
time.sleep(2)
print(f'{ogro}')
time.sleep(2)
print(f'{guerrero}')
time.sleep(1)
print('Ingresa el nombre del heroe a selecionar')
heroe_usuario = input(f'> ')

usuario = heroes[heroe_usuario.lower()]

rival = [mago, ogro, guerrero]
rival.remove(usuario)

seleccion_rival = random.choice(rival)

print(f'Inicia la batalla, el rival a pelear es {seleccion_rival}')
print('Listos para la batalla!!!')
print('3...')
time.sleep(1)
print('2...')
time.sleep(1)
print('1...')
time.sleep(1)
print('Comienza la batlla!!!')

seleccion = [seleccion_rival, usuario]
inicia = random.choice(seleccion)
turno = inicia
print(f'El primero en atacar es: {inicia}')

time.sleep(2)

comandos = ["atacar", "defender", "ataque especial", "escudo"]

while True:
    # Chequeo de fin de batalla al inicio
    if usuario.vida <= 0:
        print(f'{seleccion_rival.nombre} ha vencido a {usuario.nombre}, intentalo nuevamente')
        break
    elif seleccion_rival.vida <= 0:
        print(f'Has vencido a {seleccion_rival.nombre}, enhorabuena!!')
        break

    if turno == usuario:
        print('Ingresa solo los comandos "atacar", "defender", "ataque especial" o "escudo" para continuar')
        comando = input('> ').lower().split()

        if comando[0] == 'atacar':
            usuario.ataque(seleccion_rival)
        elif comando[0] == 'defender':
            usuario.defensa(seleccion_rival)
        elif comando[0] == 'ataque' and len(comando) > 1 and comando[1] == 'especial':
            usuario.ataque_especial(seleccion_rival)
        elif comando[0] == 'escudo':
            usuario.activar_escudo()
        else:
            print('Comando no reconocido, pierde turno')

        # Después del turno del usuario, siempre pasa al rival
        turno = seleccion_rival
        time.sleep(1)

    else:  # turno del rival
        print(f"{seleccion_rival.nombre} piensa en que hacer")
        time.sleep(2)
        seleccion_rival.decision(usuario)

        # Después del turno del rival, siempre pasa al usuario
        turno = usuario
        time.sleep(1)
