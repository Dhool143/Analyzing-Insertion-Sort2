
def insertion_sort(arr):


    for i in range(1, len(arr)):

        key = arr[i]
        j = i - 1

        
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr



test1 = [5, 2, 4, 6, 1, 3]


test2 = [45, 12, 78, 3, 56, 89, 23, 11, 67, 90, 34, 8, 100, 5, 17]


test3 = [1, 2, 3, 5, 4, 6, 7, 8, 9]

test4 = [9, 8, 7, 6, 5, 4, 3, 2, 1]


test_cases = [
    ("Small Array", test1),
    ("Large Array", test2),
    ("Nearly Sorted Array", test3),
    ("Reversed Array", test4)
]

for name, test in test_cases:
    original = test.copy()
    result = insertion_sort(test.copy())

    print(name)
    print("Original:", original)
    print("Sorted:  ", result)
    print("-" * 30)