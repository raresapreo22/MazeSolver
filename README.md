Am facut incercat sa fac un script pentru image solving.

imageTest.py este un test pentru a verifica cum functioneaza mazeSolverul pe poze. 
pentru a functiona, pozele exemplu (maze.jpg si test.png) trebuie sa fie pus in acelasi folder ca scriptul imageTest.py
modifica in cod la linia 5 : imagineOriginala = Image.open("test.jpg").convert("RGB")
                                                            ^^^^^^^ -> numele pozei 
ATENTIE REGULI DE FOLOSIRE: daca dai poze custom de pe internet asigura te:
1. ca nu au pixeli negri absolut deloc in afara labirintului, pentru ca altfel va strica algoritmul de pixelFind
2. Matricea e patratica si nu are forme iregulate
3. intrarea si iesirea in labirint trebuie sa fie fix pe marginile din stanga si dreapta, daca o intrare/iesire este pe marginile de sus sau jos nu va functiona
4. Cel mai usor, trimite regulile astea Ai-ului si spune sa iti genereze niste poze care sa respecte cerintele ca sa mai incerci si tu alte poze vezi cum merge

Daca vrei poti incerca sa implementezi un algoritm imbuntatit care permite sa pui orice intrare/iesire nu doar stanga dreapta. 
Incearca cu diverse poze si vezi ce consideri ca ar mai fi ok de modificat/imbunatatit
cred ca in final trebuie sa combinam fisierul mazeSolver.py cu asta imageTest.py si evident, dam delete la acele casete de text matrice input output. 
sau grosimea firului verde care arata path-ul rezolvat pt ca momentan este de grosime 1px foarte subtire greud de vazut
da momentan cred ca e ok daca mai imbunatatim oleaca modul de generare a pozelor.

Dupa ce termini poti sa postezi tot aici updateul
