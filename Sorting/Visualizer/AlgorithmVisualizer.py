import random
import matplotlib.pyplot as plt
from Sorting import bubbleSort, selectionSort, insertionSort, mergeSort, quickSort

def visualise(sort, name, size=20):
    numbers = random.sample(range(1, 101), size)
    steps = 0

    for arr, pos in sort(numbers):
        steps += 1
        colors = ["steelblue"] * len(arr)
        colors[pos] = "red"
        plt.cla()
        plt.title(f"{name}  |  steps: {steps}")
        plt.bar(range(len(arr)), arr, color=colors)
        plt.pause(0.05)

    plt.show()

algorithms = {"1": ("Bubble Sort", bubbleSort),
              "2": ("Selection Sort", selectionSort),
              "3": ("Insertion Sort", insertionSort),
              "4": ("Merge Sort", mergeSort),
              "5": ("Quick Sort", quickSort)
              } 

choice = input("1 Bubble, 2 Selection, 3 Insertion, 4 Merge, 5 Quick")
name, sort = algorithms[choice]
visualise(sort, name)