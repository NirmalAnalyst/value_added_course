import math
Y = [80,90,70,60]
y = [75,85,72,55]
error = []
for i in range(len(Y)):
  error.append(Y[i] - y[i])
square = []
for i in range(len(error)):
  square.append(error[i]**2)
total = sum(square)
mse = total /len(Y)
print("Mean Squared Error:",mse)