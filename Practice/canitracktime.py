import time

#there is a diference between time.time() and time.pref_counter() and i dont really know it yet.
#start = time.time()
start = time.perf_counter()

y = input("Type something: ")
print(f'You typed: \n{y}')

end = time.perf_counter()
firstTime = end - start
print(f'This task took {firstTime} seconds.')

y = input("Type something again: ")
print(f'You typed: \n{y}')

end = time.perf_counter()
secondTime = (end - start) - firstTime
totalTime = end - start
print(f'\nThe second task took -> {secondTime} <- seconds. \nThe total time for tasks is -> {totalTime} <- seconds.')