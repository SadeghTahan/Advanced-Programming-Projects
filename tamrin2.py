ehtemalat = []
s = 6**3
darsad_kol = 0
ehtemal = 0

for i in range(1,7):
    tas_aval = i
    for j in range(1,7):
        tas_dovom = j
        for k in range(1,7):
            tas_sevom = k
            ehtemal = (1 / s)*100
            ehtemalat.append('tas aval: %d' %tas_aval + 'tas dovom: %d' %tas_dovom + 'tas sevom: %d' %tas_sevom)
            ehtemalat.append('ehtemal= %.2f%%' %ehtemal)
            darsad_kol += ehtemal
for i in ehtemalat:
    print(i)
print('tamam halat momken: %d' %s + ' ehtemal har halat: %f' %ehtemal + ' darsad koli: %.2f%%' %darsad_kol)
