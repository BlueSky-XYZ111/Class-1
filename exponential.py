import time
print("ALGORITHM 3" )
print("Time complexity is 0(n^2) because there are two for loops nested. ")

num = int(input("Enter the number till which you need to find the sum: "))

start_t = time.time()

sum = 0 
iteration_count = 0 

for i in range(1, num+1):   
    for j in range(1, num+1):
        iteration_count += 1 
        sum += i 

end_t = time.time()

print(f"The sum of the first {num} natural numbers is {sum}.Time taken = {end_t - start_t} seconds. It looped in total {iteration_count} times .")