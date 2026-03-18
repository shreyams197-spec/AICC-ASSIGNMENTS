import time
import numpy as np

size = 1_000_000

start = time.time()

python_list = list(range(size))
python_result = [x * 2 for x in python_list]

end = time.time()
python_time = end - start

print("Python List Time:", python_time)

start = time.time()

numpy_array = np.arange(size)
numpy_result = numpy_array * 2

end = time.time()
numpy_time = end - start

print("NumPy Array Time:", numpy_time)
