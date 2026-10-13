N = int(input("Altura > "))
for i in range(1,N+1):
    print("*"*i)
print("\n\n")
for i in range(N,0,-1):
    print((" "*(N-i))+("*"*i))
print("\n\n")
for i in range(1,N+1):
    print("*"*i)
for i in range(N-1,0,-1):
    print("*"*i)
print("\n\n")
for i in range(1,N+1):
    print((" "*(N-i))+("*"*i))
for i in range(N-1,0,-1):
    print((" "*(N-i))+("*"*i))
print("\n\n")
for i in range(1,N+1):
    print((" "*(N-i))+("*"*(i*2-1)))
print("\n\nAl revez\n\n")
for i in range(N,0, -1):
    print((" "*(N-i))+("*"*(i*2-1)))
print("\n\n")
for i in range(1,N+1):
    print((" "*(N-i))+("*"*(i*2-1)))
for i in range(N-1,0, -1):
    print((" "*(N-i))+("*"*(i*2-1)))