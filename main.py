import matplotlib.pyplot as plt
import statistics
import math
import os 
import sys

def oblicz_statystyki_i_zapisz(numbers):
    count = len(numbers)
    total_sum = sum(numbers)
    
    average = total_sum / count if count > 0 else 0
    positives = len([num for num in numbers if num > 0])
    negatives = len([num for num in numbers if num < 0])
    zeros = len([num for num in numbers if num == 0])
    max_value = max(numbers)
    min_value = min(numbers)
    
    try:
        variance = statistics.variance(numbers)
        std_dev = math.sqrt(variance)
    except statistics.StatisticsError:
        variance = 0.0
        std_dev = 0.0

    reversed_numbers = numbers[::-1]

    wyniki_tekst = (
        "--- WYNIKI ANALIZY SEKWEJCI LICZB ---\n"
        f"Liczby wprowadzone: {numbers}\n"
        f"Liczby w odwrotnej kolejności: {reversed_numbers}\n" 
        "-------------------------------------\n"
        f"Liczb wprowadzonych: {count}\n"
        f"Suma: {total_sum}\n"
        f"Średnia: {average:.2f}\n"
        f"Największa: {max_value}\n"
        f"Najmniejsza: {min_value}\n"
        f"Dodatnie: {positives}, Ujemne: {negatives}, Zera: {zeros}\n"
        f"Wariancja: {variance:.2f}\n" 
        f"Odchylenie standardowe: {std_dev:.2f}\n" 
        "-------------------------------------\n"
    )

    file_name = "wyniki_analizy.txt"
    try:
        with open(file_name, "a") as f:
            f.write(wyniki_tekst + "\n")
        print(f"\n[INFO] Wyniki analizy zostały zapisane do pliku: {os.path.abspath(file_name)}")
    except Exception as e:
        print(f"\n[BŁĄD] Nie udało się zapisać do pliku: {e}")

    return wyniki_tekst, positives, negatives, zeros, count

def wizualizacja_danych(numbers, positives, negatives, zeros, count):
    if count == 0:
        return

    plt.figure(figsize=(15, 5))

    plt.subplot(1, 3, 1)
    plt.hist(numbers, bins=range(min(numbers), max(numbers) + 2), edgecolor='black')
    plt.title("Histogram Liczb")
    plt.xlabel("Wartość")
    plt.ylabel("Częstość")
    
    plt.subplot(1, 3, 2)
    counts = [positives, negatives, zeros]
    labels = ["Dodatnie", "Ujemne", "Zera"]
    colors = ['green', 'red', 'gray']
    plt.bar(labels, counts, color=colors)
    plt.title("Zestawienie: Dodatnie/Ujemne/Zera")
    
    plt.subplot(1, 3, 3)
    plt.plot(range(1, count + 1), numbers, marker='o', linestyle='-')
    plt.title("Wykres Kolejności Liczb")
    plt.xlabel("Indeks liczby")
    plt.ylabel("Wartość")
    plt.grid(True)

    plt.tight_layout()
    plt.show()

def analiza_petla():
    while True:
        print("\n" + "="*50)
        print("PROGRAM ANALIZY SEKWEJCI LICZB (LABORATORIUM 2)")
        print("="*50)
        
        input_string = input("Wprowadź liczby całkowite oddzielone spacjami (lub 'q' aby zakończyć): ")

        if input_string.lower() == 'q':
            print("Zakończenie programu.")
            break 

        if not input_string.strip():
            print("Nie wprowadzono żadnych danych. Spróbuj ponownie.")
            continue

        try:
            numbers_as_strings = input_string.split()
            numbers = [int(num) for num in numbers_as_strings]

            if not numbers:
                print("Nie wprowadzono żadnych poprawnych liczb.")
                continue

            wyniki_tekst, positives, negatives, zeros, count = oblicz_statystyki_i_zapisz(numbers)
            print(wyniki_tekst)
            wizualizacja_danych(numbers, positives, negatives, zeros, count)

        except ValueError:
            print("\n[BŁĄD] Wprowadź tylko LICZBY CAŁKOWITE oddzielone spacjami. Spróbuj ponownie.")
            continue 

if __name__ == "__main__":
    analiza_petla()