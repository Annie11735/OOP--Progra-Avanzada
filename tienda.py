class Producto():
    def __init__(self,nom, precio, stock):
        self.nombre=nom
        self.precio=precio
        self.stock=stock

    def aplicar_descuento(self, porcentaje):
        self.precio*=(1-porcentaje)
        print(f"El nuevo precio del producto {self.nombre} es {self.precio}")

    def  actualizar_stock (self,cantidad):
        if (self.stock+cantidad)<0:
            print("No hay suficiente stock")
        else:
            self.stock+=cantidad
            print(f"El nuevo stock de {self.nombre} es {self.nombre}")

class Categoria():
    def __init__(self,nomb):
        self.nombre_cat=nomb
        self.lista=[]

    def agrega_producto(self,producto):
        self.lista.append(producto)
        print(f"El producto {producto.nombre} se agrego a la lista")
        

