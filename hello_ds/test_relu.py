import matplotlib.pyplot as plt
from d2l import mxnet as d2l

from mxnet import autograd, np, npx
npx.set_np()  # dùng chế độ numpy mới

x = np.linspace(-8.0, 8.0, 100)  # Generate a range for plotting
x.attach_grad()  # yêu cầu MXNet lưu gradient của x

with autograd.record():   # bắt đầu ghi lại các phép toán
    y = npx.relu(x)  # áp dụng hàm ReLU
print(y)
print(x)
d2l.set_figsize()
plt.plot(x, y)
plt.xlabel('x')
plt.ylabel('ReLU(x)')
plt.title('ReLU Function')
plt.grid(True)
plt.savefig('relu_plot.png')
plt.show()


