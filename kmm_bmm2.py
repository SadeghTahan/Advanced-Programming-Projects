#بررسی عدد اول
def adad_aval(x):
    if x < 2:
        return False
    for i in range(2,x):
        if x % i == 0:
            return False
    return True
#تجزیه به عناصر اول
def tajzieh(x):
    anasor_aval = []
    if adad_aval(x):
        anasor_aval.append(x)
    else:
        i = 2
        while i <= x:
            if x % i == 0:
                anasor_aval.append(i)
                x = x//i
            else:
                i += 1
                while adad_aval(i)!=True:
                    i += 1
    return anasor_aval
#محاسبه ک.م.م
def kmm(x , y):
    moshtarek = []
    k = 1
    for i in Tx:
        if i in Ty:
            if Tx.count(i) > Ty.count(i) and i not in moshtarek:
                for _ in range(0 , Tx.count(i)):
                    moshtarek.append(i)
            elif Tx.count(i) < Ty.count(i) and i not in moshtarek:
                for _ in range(0 , Ty.count(i)):
                    moshtarek.append(i)
    for i in moshtarek:
        k *= i
    for i in Tx:
        if i not in moshtarek:
            k *= i
    for j in Ty:
        if j not in moshtarek:
            k *= j
    return k 
#محاسبه ب.م.م
def bmm(x , y):
    moshtarek = []
    b = 1
    for i in Tx:
        if i in Ty:
            if Tx.count(i) < Ty.count(i) and i not in moshtarek:
                for _ in range(0 , Tx.count(i)):
                    moshtarek.append(i)
            elif Tx.count(i) > Ty.count(i) and i not in moshtarek:
                for _ in range(0 , Ty.count(i)):
                    moshtarek.append(i)
    for i in moshtarek:
        b *= i

    return b
#حلقه اصلی
x = int(input('adad aval= '))
y = int(input('adad dovom= '))
Tx = tajzieh(x)
Ty = tajzieh(y)
print(kmm(x , y))
print(bmm(x , y))