# formulario.py

def formulario():
    print("=== FORMULARIO BÁSICO ===")

    nombre = input("Ingrese su nombre: ")
    apellido = input("Ingrese su apellido: ")
    cedula = input("Ingrese su cédula: ")
    correo = input("Ingrese su correo: ")
    telefono= input("Ingrese su numero de celular:")
    fecha_nacimiento = input("Ingrese su fecha de nacimiento (DD/MM/AAAA): ")

    print("\n=== DATOS INGRESADOS ===")
    print(f"Nombre: {nombre}")
    print(f"Apellido: {apellido}")
    print(f"Cédula: {cedula}")
    print(f"Correo: {correo}")
    print(f"celular: {telefono}")
    print(f"Fecha de nacimiento: {fecha_nacimiento}")

if __name__ == "__main__":
    formulario()
