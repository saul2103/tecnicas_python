class libros:
    
    def __init__(self, titulo, autor, paginas):
        self.titulo=titulo
        self.autor=autor
        self.paginas=paginas

    def mostrar(self):
        print(f"Titulo: {self.titulo}")
        print(f"Autor: {self.autor}")
        print(f"Paginas: {self.paginas}")
        print(f"-"*30)
    
    def tiempo_lectura(self):
            minutos=self.paginas*2
            horas=minutos//60
            minutos_restantes= minutos%60

            if horas>0:
                print(f"Tiempo estimado de lectura: {horas} hora(s) y {minutos_restantes} minuto(s)")
            else:
                print(f"Tiempo estimado de lectura: {minutos} minuto(s)")
                print("-"*30)

#objeto 1
mi_libro1 = libros("Cien años de soledad", "Gabriel Garcia Marquez", 496)
print("Informacion del libro 1:")
mi_libro1.mostrar()
mi_libro1.tiempo_lectura()
print(f"El libro '{mi_libro1.titulo}' tiene {mi_libro1.paginas} paginas")

#objeto 2
mi_libro2 = libros("El principito", "Antoine de Saint-Exupery", 96)
print("Informacion del libro 2:")
mi_libro2.mostrar()
mi_libro2.tiempo_lectura()
print(f"El libro '{mi_libro2.titulo}' tiene {mi_libro2.paginas} paginas")