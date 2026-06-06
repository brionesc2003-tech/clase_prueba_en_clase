#nombre, telefono ,correo y metodo para presentar

class contacto:
    def __init__(self, nombre, telefono, correo):
        self.nombre = nombre
        self.telefono = telefono
        self.correo = correo
        
    def imprimir(self):
        return f'hola, {self.nombre}, tu telefono es: {self.telefono} y tu correo: {self.correo}'
    
persona = contacto('juan', 94888383, 'admin@gmail.com')
print(persona.imprimir())

