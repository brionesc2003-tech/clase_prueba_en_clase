#nombre, telefono, correo, metodo para mostrar contacto


class contacto():
    def __init__(self, nombre, telefono, correo):
        self.nom = nombre
        self.tel = telefono
        self.corr = correo
        
    def informacion1(self):
        return f'nombre: {self.nom}\ntelefono: {self.tel}\ncorreo: {self.corr}'
    
contac = contacto('pepe', 993939, 'addd@gmail.com')
print(contac.informacion1())

#clase productocon : nombre, precio, stock, metodo para actualizar stock
class producto():
    def __init__(self, nombre2, precio, stock):
        self.nomb = nombre2
        self.pre = precio
        self.sto = stock
        
    def resultado(self):
        return f'nombre: {self.nomb}\nprecio: {self.pre}\nstock: {self.sto}'
    
usuario = producto('john', 25, 55)
print(usuario.resultado())

producto(stock(-5))
