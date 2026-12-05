def kmm(x , y):
    kmm = x*y
    for i in range(1 , y):
        mazrab = x*i
        if mazrab % y == 0:
            kmm = mazrab
            break
    return kmm

def bmm(x , y):
    if x<y: kochike = x
    else: kochike = y
    
    for i in range(1 , kochike+1):
        if x % i==0 and y % i==0:
            bmm = i
    return bmm

x = int(input('adad aval o vared kon: '))
y = int(input('adad dovom o vared kon: '))
print('bmm mishe: ',bmm(x , y) , ' ' , 'kmm mishe: ' ,kmm(x , y))