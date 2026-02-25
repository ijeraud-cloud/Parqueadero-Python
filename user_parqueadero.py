class Usuario: 
    def _init_(self, name, cedula, tipo_usuario):
        self.name = name 
        self.cedula = cedula
        self.tipo_usuario = tipo_usuario
        
    def get_nombre(self):
        return self.name
    def set_nombre(self, nuevo_nombre):
        self.name = nuevo_nombre
        
    def get_cedula(self):
        return self.cedula
    def set_cedula(self, nueva_cedula):
        self.cedula = nueva_cedula
        
    def get_tipo_usuario(self):
        return self.tipo_usuario
    def set_tipo_usuario (self, nuevo_tipo_usuario):
        self.tipo_usuario = nuevo_tipo_usuario
    
    def imprimir_dato(self):
        print(f"nombre: {self.name}")
        print(f"cedula: {self.cedula}")
        print(f"tipo_ususario: {self.tipo_usuario}")