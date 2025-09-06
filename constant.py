# Problem : Find out the sum of the first "n" natural numbers

import time 
print("ALGORITHM 1 ")

"""
Formula - 
1+2+3+4+......+n = n*(n+1)/2
Time complexity of this algorithm : 0(1) {iterates once only }
"""

num = int(input("Enter the number till which you need to find the sum: "))
start_t = time.time()
sum = num*(num+1)/2
end_t = time.time()
print(f"The sum of the first {num} natural numbers is {sum}. Time taken = {end_t - start_t} seconds.")
