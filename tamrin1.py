ehtemalat = []

def factoriel(a):
    factor = 1
    for i in range(1 , a+1):
        factor *= i
    return factor

def tarkib(r , b , y):
    n = r+b+y
    k = 3
    return (factoriel(n) / (factoriel(k) * factoriel(n-k)))

def pishamad():
    darsad_koli = 0
    for i in range(0,4):
        red = i
        A = factoriel(r) / (factoriel(i) * factoriel(r-i))
        for j in range(0,4):
            blue = j
            B = factoriel(b) / (factoriel(j) * factoriel(b-j))
            for k in range(0,4):
                yellow = k
                C = factoriel(y) / (factoriel(k) * factoriel(y-k))
                if red+blue+yellow == 3:
                    ehtemal = (A*B*C)/tarkib(r , b , y)*100
                    ehtemalat.append('darsad ehtemal = %.2f%%' %ehtemal)
                    ehtemalat.append('red= ' + str(red) + ' blue= ' + str(blue) + ' yellow= ' + str(yellow) )
                    darsad_koli += ehtemal
    return ehtemalat , darsad_koli

r = int(input('enter number of red balls: '))
b = int(input('enter number of blue balls: '))
y = int(input('enter number of yellow balls: '))
ehtemalat, darsad_koli = pishamad()
for ehtemal in ehtemalat:
    print(ehtemal)
print('darsad kol = %.2f%%' %darsad_koli)