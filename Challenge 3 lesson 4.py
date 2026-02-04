kata_rahasia = "phython"
tebakan = input("Tebak kata rahasia nya!:")
while True:
    tebakan = input("Tebak kata rahasia nya!:")
    if tebakan == kata_rahasia:
        print('Anda benar!')
        break
    else:
        if tebakan != kata_rahasia:
            print('Coba lagi!')




