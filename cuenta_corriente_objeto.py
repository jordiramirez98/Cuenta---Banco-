from cuenta_corriente_main import cuenta_corriente

def main():
    titular1 = cuenta_corriente("Juan Perez", 1000.0)
    titular2 = cuenta_corriente("Maria Gomez", 500.0)

    cuenta_corriente.transferencia(titular1, titular2, 300.0)
    
    print(titular1.get_datos_cuenta())
    print(titular2.get_datos_cuenta())

if __name__ == "__main__":
    main()