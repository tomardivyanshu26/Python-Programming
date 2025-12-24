import numpy as np
a=np.random.randint(1,100,10)
y=np.random.randint(1,100,10)
m=4
b=[]
for i in range(10):
    y_pred=m*a[i]
    b.append((y[i]-y_pred)**2)
    print(y_pred,y[i])
mse=np.mean(b)
print(mse)
