# Algorytmy z Powracaniem: Cykle Hamiltona i Eulera

## Konfiguracja sprzętowa
- Procesor (CPU): Intel® Core i7-1185G7
- Pamięć RAM: 32 GB DDR4
- System operacyjny: Windows 11
- Interpreter: Python 3.14.3 (zwiększony limit rekurencji do 20000)

## Wymagane biblioteki
- Matplotlib
- Pandas

## Struktura plików i dane wyjściowe
- `src/` – moduły systemowe (reprezentacje, generatory, implementacje algorytmów, wizualizator).
- `data/` – zrzuty wygenerowanych instancji grafów (`.txt`).
- `results/czasy_obliczen.csv` – zagregowane wyniki czasów wykonania algorytmów.
- `results/*.png` – wyrenderowane wykresy powierzchniowe 3D $t=f(n,s)$ dla reprezentacji i algorytmów.

## Implementacje analityczne
1. **Algorytm Robertsa-Floresa (Cykl Hamiltona):** Metoda dokładna z powracaniem (backtracking). Złożoność pesymistyczna: $O(n!)$.
2. **Algorytm Fleury'ego (Cykl Eulera):** Metoda konstrukcyjna z destrukcją krawędzi (DFS). Złożoność pesymistyczna: $O(E^2)$.