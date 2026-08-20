import numpy as np
np.random.seed(123)
final_tails=[]
for _ in range(100):
    tails = 0
    for _ in range(10):
        coin = np.random.randint(0, 2)
        tails += coin
    final_tails.append(tails)
print(final_tails)