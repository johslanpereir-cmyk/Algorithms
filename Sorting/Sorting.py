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

#Merge Sort
def mergeSort(arr, start=0, end=None):
    if end is None:
        end = len(arr)
    if end - start <= 1:
        return
    mid = (start + end) // 2

    yield from mergeSort(arr, start, mid)
    yield from mergeSort(arr, mid, end)

    left_half = arr[start:mid]
    right_half = arr[mid:end]

    left_array_index = 0
    right_array_index = 0
    sorted_index = start

    while left_array_index < len(left_half) and right_array_index < len(right_half):
        if left_half[left_array_index] <= right_half[right_array_index]:
            arr[sorted_index] = left_half[left_array_index]
            left_array_index += 1
        else:
            arr[sorted_index] = right_half[right_array_index]
            right_array_index += 1
        yield arr, sorted_index
        sorted_index += 1

    while left_array_index < len(left_half):
        arr[sorted_index] = left_half[left_array_index]
        left_array_index += 1
        yield arr, sorted_index
        sorted_index += 1

    while right_array_index < len(right_half):
        arr[sorted_index] = right_half[right_array_index]
        right_array_index += 1
        yield arr, sorted_index
        sorted_index += 1
#Quick Sort
def quickSort(arr, start=0, end=None):
    if end is None:
        end = len(arr)
    if end - start <= 1:
        return

    mid = (start + end) // 2
    arr[mid], arr[end - 1] = arr[end - 1], arr[mid]
    pivot = arr[end - 1]
    boundary = start

    for i in range(start, end - 1):
        if arr[i] < pivot:
            arr[i], arr[boundary] = arr[boundary], arr[i]
            boundary += 1
        yield arr, i

    arr[boundary], arr[end - 1] = arr[end - 1], arr[boundary]
    yield arr, boundary

    yield from quickSort(arr, start, boundary)
    yield from quickSort(arr, boundary + 1, end)