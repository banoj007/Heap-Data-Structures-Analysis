

import random
import time
import matplotlib.pyplot as plt

# -----------------------
# Max-Heap Utilities
# -----------------------
def heapify(arr, n, i):
    """Ensures the heap property for node i in an array of size n."""
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and arr[left] > arr[largest]:
        largest = left
    if right < n and arr[right] > arr[largest]:
        largest = right

    # If root is not the largest, swap and continue heapifying
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)

def heapsort(arr):
    """Implements Heapsort using a max heap."""
    n = len(arr)

    # Build max heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    # Extract elements one by one
    for i in range(n - 1, 0, -1):
        arr[i], arr[0] = arr[0], arr[i]  # Move max to end
        heapify(arr, i, 0)  # Re-heapify the reduced heap
    return arr


# -----------------------
# Other Sorting Algorithms for Comparison
# -----------------------
def quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = random.choice(arr)
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quicksort(left) + middle + quicksort(right)

def mergesort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        left = arr[:mid]
        right = arr[mid:]

        mergesort(left)
        mergesort(right)

        i = j = k = 0
        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1
            k += 1
        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1
        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1
    return arr


# -----------------------
# Empirical Comparison
# -----------------------
def measure_time(sort_fn, arr):
    start = time.time()
    sort_fn(arr)
    return time.time() - start

def compare_sorts():
    sizes = [1000, 5000, 10000, 20000]
    distributions = {
        "Random": lambda n: [random.randint(0, 10000) for _ in range(n)],
        "Sorted": lambda n: list(range(n)),
        "Reverse": lambda n: list(range(n, 0, -1))
    }

    for dist_name, generator in distributions.items():
        print(f"\n=== {dist_name} Arrays ===")
        heap_times, quick_times, merge_times = [], [], []

        for n in sizes:
            arr1 = generator(n)
            arr2 = arr1.copy()
            arr3 = arr1.copy()

            heap_t = measure_time(heapsort, arr1)
            quick_t = measure_time(quicksort, arr2)
            merge_t = measure_time(mergesort, arr3)

            heap_times.append(heap_t)
            quick_times.append(quick_t)
            merge_times.append(merge_t)

            print(f"Size {n}: HeapSort={heap_t:.4f}s, QuickSort={quick_t:.4f}s, MergeSort={merge_t:.4f}s")

        # Plot results
        plt.figure()
        plt.plot(sizes, heap_times, marker='o', label="HeapSort")
        plt.plot(sizes, quick_times, marker='s', label="QuickSort")
        plt.plot(sizes, merge_times, marker='^', label="MergeSort")
        plt.xlabel("Input Size (n)")
        plt.ylabel("Running Time (seconds)")
        plt.title(f"Sorting Algorithm Comparison — {dist_name} Input")
        plt.legend()
        plt.grid(True)
        plt.show()

if __name__ == "__main__":
    compare_sorts()

