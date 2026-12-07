import numpy as np

n = int(input("Enter the size of the array (between 2 and 100): "))                      #take size of array from user
numbers = list(map(int, input("Enter the elements of the array: ").split()))             #create an array of integers from user input

if not 2 <= n <= 100:                                                                    #checks if the size of the array is between 2 and 100
    print("Invalid array size")
    exit()                                                                               #Exit the program if the size is invalid

if len(numbers) != n:                                                                    #checks if the number of elements entered matches the specified size  
    print("Incorrect number of elements")
    exit()

arr = np.array(numbers)

print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print(f"Mean: {np.mean(arr):.2f}")
print("Odd-indexed elements:", arr[1::2])
print("Array after adding 5:", arr + 5)