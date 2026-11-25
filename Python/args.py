from sys import argv
import mi_libreria
if (len(argv) != 2) or not argv[1].isnumeric():
    print("Usage: args [number to check]")
    raise SystemExit
print(mi_libreria.es_primo(int(argv[1])))
