class Mascota:
    # Metodo constructor: inicializa los atributos del objeto
    def __init__(self, nombre, edad, especie, energia_inicial):
        # Atributos publicos (Abstraccion basica)
        self.nombre = nombre
        self.edad = edad
        self.especie = especie
        # Atributos privados (Encapsulamiento con doble guion bajo)
        self.__energia = energia_inicial

    # Metodo para mostrar informacion de la mascota
    def mostrar_datos(self):
        return f"Mascota: {self.nombre} | Especie: {self.especie} | Edad: {self.edad} años"

    # Metodo que realiza una accion (Interaccion con el objeto)
    def jugar(self):
        if self.__energia >= 20:
            self.__energia -= 20
            return f" ¡{self.nombre} está jugando felizmente! Su energía bajó."
        else:
            return f"{self.nombre} esta muy cansado para jugar. Necesita alimentarse."
    # Metodo para modificar el atributo protegido de forma segura
    def alimentar(self):
        self.__energia += 15
        return f"Has alimentado a {self.nombre}. Su energía ha subido."
    # Metodo para consultar el estado del atributo protegido desde fuera 
    def obtener_energia(self):
        return f"La energía actual de {self.nombre} es: {self.__energia}"
if __name__ == "__main__":
    print("--- REGISTRO Y SIMULACION DE MASCOTAS --- \n")
    # Creacion del objeto Luna
    mascota1 = Mascota("Luna", 3, "Perro", 100)
    
    # Demostracion en la terminal 
    print(mascota1.mostrar_datos())
    print(mascota1.jugar())
    print(mascota1.obtener_energia())
    print(mascota1.alimentar())
    print(mascota1.obtener_energia())
    
    