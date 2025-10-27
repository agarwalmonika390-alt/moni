import random 
import time
import matplotlib.pyplot as plt

def sort(arr):
 if len(arr) <=1:
  return(arr)
    
 plot= arr[0]
 left=[y for y in arr[1:] if y<=plot]
 right=[y for y in arr[1:] if y>=plot]
 return sort(left)+[plot]+sort(right)
sizes=[300,600,900,12000,1500]
time=[]
for n in sizes:
  arr= [random.randint(1,1000) for __ in range(n)]
  print(arr)
  start=time.time()
  print(sort(arr))
  end=time.time()
  time.append(end-start)
  print(time)

  plt.plot(sizes,time,marker='o')
  plt.title('sort:time vs number of elements')
  plt.xlabel('number of elements')
  plt.ylabel('time taken in seconds')
  plt.grid(True)
  plt.show()
 



