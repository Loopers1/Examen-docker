import sys

# El valor por defecto es 10
n = 10

# Si se recibe un argumento, se intenta convertir a entero
if len(sys.argv) > 1:
    try:
        n = int(sys.argv[1])
    except ValueError:
        pass

for i in range(1, n + 1):
    print(i)
