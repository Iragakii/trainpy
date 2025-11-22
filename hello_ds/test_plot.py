import matplotlib.pyplot as plt 

from d2l import mxnet as d2l 
from mxnet import autograd , np  , npx 
npx.set_np()

x = np.linspace(-8.0 , 8.0 , 50)

x.attach_grad()

with autograd.record():
    y = npx.relu(x)

d2l.set_figsize()
plt.plot(x, y)
plt.xlabel('x')
plt.ylabel('ReLU(x)')
plt.title('ReLU Function')
plt.grid(True)
plt.savefig('relu_plot.png')
plt.show()