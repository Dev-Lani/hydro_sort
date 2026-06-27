import time 

def hydro_sort(arr):
    n = len(arr) 
    if n <= 1:  
        return arr
    wave = n // 2  
    while wave > 0:
        swaps = 0 
        for i in range(n - wave):
            if arr[i] > arr[i + wave]:
                arr[i], arr[i + wave] = arr[i + wave], arr[i] 
                swaps += 1 
        if swaps > n // 10:      
            wave = max(1, wave - wave // 3)
        else:                 
            wave //= 2
        if wave == 1 and swaps == 0:
            break
    return arr


input_str = input("Enter numbers separated by spaces: ")
data = [int(x) for x in input_str.split()]

start_time = time.time() 
sorted_data = hydro_sort(data) 
end_time = time.time() 

print("Original:", data)
print("Sorted:", sorted_data)
print(f"Sorting took {end_time - start_time:.6f} seconds")