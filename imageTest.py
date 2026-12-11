from PIL import Image
from collections import deque

#Imaginea Originala
imagineOriginala = Image.open("test.jpg").convert("RGB")

#Copia Imaginii Originale
imagine = imagineOriginala.convert("L")
m, n = imagine.size

#Transformarea Imaginii Intr-o Matrice de 0 si 1
a=[]
for i in range(n):
    lin=[]
    for j in range(m):
        pixel=imagine.getpixel((j,i))
        if pixel<128:
            lin.append(1)
        elif pixel>=128:
            lin.append(0)
    a.append(lin)

#Determinarea Limitelor Labirintului
imin=n
imax=-1
jmin=m
jmax=-1

for i in range(n):
    for j in range(m):
        if a[i][j]==1:
            if i<imin:
                imin=i
            if i>imax:
                imax=i
            if j<jmin:
                jmin=j
            if j>jmax:
                jmax=j

if imax==-1:
    print("Imaginea Nu Contine Pereti!")
    raise SystemExit

#Decuparea Matricei
b=[]
for i in range(imin,imax+1):
    lin=[]
    for j in range(jmin,jmax+1):
        lin.append(a[i][j])
    b.append(lin)

a=b
del b

n=len(a)
m=len(a[0])

#Detectarea Intrarii Si Iesirii
iS=-1
jS=0
iF=-1
jF=m-1

#Cautarea Intrarii In Stanga
nr=0
for i in range(n):
    if a[i][0]==0:
        nr+=1
    else:
        nr=0

    if nr==10:
        iS=i
        break

#Cautarea Iesirii In Dreapta
nr=0
for i in range(n):
    if a[i][m-1]==0:
        nr+=1
    else:
        nr=0

    if nr==10:
        iF=i
        break

#Verificarea Existentei Deschiderilor
if iS==-1 or iF==-1:
    print("Nu Au Fost Gasite Deschiderile!")
    raise SystemExit

print("Start:", iS,jS)
print("Final:", iF,jF)

#Adaugarea Matricei De Distanta
dist=[]
for i in range(n):
    lin=[]
    for j in range(m):
        lin.append(-1)
    dist.append(lin)

#Initializarea Pozitiei De Start
i=iS
j=jS
dist[i][j]=0

#Creez Coada Pentru Algoritmul Lee
q=deque()
q.append((i,j))

#Algoritmul Lee
while len(q)>0:
    i,j=q.popleft()

    if j+1<m and a[i][j+1]==0 and dist[i][j+1]==-1:
        dist[i][j+1]=dist[i][j]+1
        q.append((i,j+1))

    if j>0 and a[i][j-1]==0 and dist[i][j-1]==-1:
        dist[i][j-1]=dist[i][j]+1
        q.append((i,j-1))

    if i+1<n and a[i+1][j]==0 and dist[i+1][j]==-1:
        dist[i+1][j]=dist[i][j]+1
        q.append((i+1,j))

    if i>0 and a[i-1][j]==0 and dist[i-1][j]==-1:
        dist[i-1][j]=dist[i][j]+1
        q.append((i-1,j))

#Verificarea Existentei Unui Drum Valid
if dist[iF][jF]==-1:
    print("Labirintul Nu Are Drum Valid!")
    raise SystemExit

print("Lungimea Drumului:",dist[iF][jF])

#Coordonatele Pozitiei Finale
i=iF
j=jF

#Reconstituirea Drumului Minim
while dist[i][j]!=0:
    if j+1<m and dist[i][j+1]==dist[i][j]-1:
        a[i][j]=2
        j+=1

    elif j>0 and dist[i][j-1]==dist[i][j]-1:
        a[i][j]=2
        j-=1

    elif i+1<n and dist[i+1][j]==dist[i][j]-1:
        a[i][j]=2
        i+=1

    elif i>0 and dist[i-1][j]==dist[i][j]-1:
        a[i][j]=2
        i-=1

a[i][j]=2

#Colorarea Drumului Pe Imaginea Originala
for i in range(n):
    for j in range(m):
        if a[i][j]==2:
            imagineOriginala.putpixel((j+jmin,i+imin),(0,255,0))

#Salvarea Si Afisarea Imaginii Rezolvate
imagineOriginala.save("mazeRezolvat.png")
imagineOriginala.show()