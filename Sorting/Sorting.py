#Insertion Sort
def insertionSort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i-1
        while j>=0 and arr[j] > key:
            arr[j+1] = arr[j]
            j-= 1
            yield arr, j+1
        arr[j+1] = key
        yield arr, j+1

#Bubble Sort
def bubbleSort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(n-1-i):
            if arr[j]>arr[j+1]:
                arr[j+1],arr[j] = arr[j], arr[j+1]
                swapped = True
            yield arr, j+1
        if not swapped:
            break

#Selection Sort
def selectionSort(arr):
    n = len(arr)
    for i in range(n):
        min_index = i
        for j in range(i+1,n):
            if arr[j] < arr[min_index]:
                min_index = j
            yield arr, j
        arr[i], arr[min_index] = arr[min_index], arr[i]
        yield arr, i

       