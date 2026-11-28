def bubble_sort_recursive(arr):
    def bubble_recursive(arr, n, snapshots):
        # Base case: If the array size is 1, return as it is already sorted
        if n == 1:
            return
        
        # One pass of bubble sort. After this pass, the largest element is at the end.
        swapped = False
        for i in range(n - 1):
            if arr[i] > arr[i + 1]:
                # Swap elements if they are in the wrong order
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True
                # Capture the current state of the array after the swap
                snapshots.append(arr[:])

        # If no elements were swapped, the array is already sorted
        if not swapped:
            return

        # Recursive call for the remaining unsorted array
        bubble_recursive(arr, n - 1, snapshots)

    snapshots = []
    bubble_recursive(arr, len(arr), snapshots)
    return snapshots

# Example usage:
snapshots = (bubble_sort_recursive([1, 5, 4, 7, 3, 2, 6]))
for snapshot in snapshots:
    print (snapshot);
    print ("\n")
