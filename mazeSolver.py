from collections import deque
from tkinter import *
from tkmacosx import Button
#Creez Terminalul Aplicatiei Unde Va Rula Programul MazeSolver
fereastra = Tk()
fereastra.title("Maze Solver")
fereastra.geometry("1000x700")

#Titlu Aplicatie
titlu = Label(fereastra, text="Maze Solver", font=("Arial", 30, "bold"),fg="red")
titlu.place(x=500, y=100, anchor="center")

#Informatii Utilizare Aplicatie
regulaText = Label(fereastra, text="Labirintul Trebuie Sa Fie Format Numai Din Caracterele # si . Acestea Reprezentand peretele -> # si drumul -> .", font=("Arial", 13, "italic"), fg="white")
regulaText.place(x=20, y=180)

#Caseta De Input A Labirintului/Matricei
casetaIntrare = Text(fereastra, width=35, height=20, highlightbackground="gray", highlightthickness=2, highlightcolor="white")
casetaIntrare.place(x=250, y=400, anchor="center")
text_informativ_intrare = Label(fereastra, text="Adauga Labirintul AICI", font=("Italic", 13, "bold"),fg="white")
text_informativ_intrare.place(x=250, y=550, anchor="center")

#Caseta De Output A Labirintului/Matricei
casetaIesire = Text(fereastra, width=35, height=20, highlightbackground="gray", highlightthickness=2, highlightcolor="white")
casetaIesire.place(x=750, y=400, anchor="center")
text_informativ_iesire = Label(fereastra, text="Labirintul Rezolvat Apare AICI", font=("Italic", 13, "bold"),fg="white")
text_informativ_iesire.place(x=750, y=550, anchor="center")

#Tag Pentru Culoarea Drumului Rezolvat
casetaIesire.tag_config("drum", foreground="#00FF00")

def rezolvaButon():
    continut = casetaIntrare.get("1.0", "end-1c")
    casetaIesire.delete("1.0", "end")

    a = []
    for i in continut.splitlines():
        a.append(i.split())

    #Citirea Si Verificarea Labirintului Din Fisier
    n=len(a)
    m=len(a[0])
    for i in range(n):
        for j in range(m):
            if a[i][j]!="." and a[i][j]!="#":
                casetaIesire.insert("end", "Ai Inserat Un Labirint Incompatibil!")
                return
            elif a[i][j]==".":
                a[i][j]=0
            elif a[i][j]=="#":
                a[i][j]=1

    #Adaugarea unei matrici de distanta initializata cu -1 pt fiecare element
    dist=[]
    for i in range(n):
        lin=[]
        for j in range(m):
            lin.append(-1)
        dist.append(lin)

    #Detectarea Deschiderilor Labirintului Si Creearea Pozitiei de Start
    iS=0
    jS=0
    iF=0
    jF=0
    deschideri=[]
    for i in range(n):
        for j in range(m):
            if i==0 or j==0 or i==n-1 or j==m-1:
                if a[i][j]==0:
                    deschideri.append((i,j))

    #Verificare Daca Labirintul Are Fix 1 intrare si 1 iesire
    if len(deschideri) !=2:
        casetaIesire.insert("end", "Ai Inserat Un Labirint Incompatibil!")
        return
    else:
        iS,jS=deschideri[0]
        iF,jF=deschideri[1]

    i=iS
    j=jS
    dist[i][j]=0
    print((iS, jS), (iF, jF))

    #Creez o coada pentru memorarea pozitiilor de explorat
    q=deque()
    q.append((i,j))  #Adaugam coordonatele de start in coada ca primul element

    #Incepem parcurgerea Cozii
    while len(q)>0:
        i,j = q.popleft()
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

    #Coordonatele pozitiei finale
    i=iF
    j=jF
    #Verificare Daca Labirintul Are Macar o Solutie Valida / Poate fi Rezolvat
    if dist[iF][jF]==-1:
        casetaIesire.insert("end", "Labirintul Nu Are Drum Valid Pentru Rezolvare")
        fereastra.mainloop()
        return
    while dist[i][j]!=0:
        if j+1<m and dist[i][j+1] == dist[i][j]-1:
            a[i][j]=2
            j+=1
        elif j>0 and dist[i][j-1] == dist[i][j]-1:
            a[i][j]=2
            j-=1
        elif i+1<n and dist[i+1][j] == dist[i][j]-1:
            a[i][j]=2
            i+=1
        elif i>0 and dist[i-1][j] == dist[i][j]-1:
            a[i][j]=2
            i-=1

    a[i][j]=2
                
    #Afisarea Labirintului Rezolvat
    for i in range(n):
        for j in range(m):
            if a[i][j]==0:
                casetaIesire.insert("end", ". ")
            elif a[i][j]==1:
                casetaIesire.insert("end", "# ")
            elif a[i][j]==2:
                casetaIesire.insert("end", ". ", "drum")
        casetaIesire.insert("end", "\n")

#Button De Start Maze Solver
buton = Button(fereastra, text="Solve!", font=("Arial", 16, "bold"), bg="Green", fg="black", command=rezolvaButon)
buton.place(x=500, y=600, anchor="center")

fereastra.mainloop()

