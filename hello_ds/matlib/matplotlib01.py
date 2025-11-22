import matplotlib as mpl 
import matplotlib.pyplot as plt 
from PIL import Image 

input_folder = "D:/destop/VS/py/hello_ds/testtrainsize/cafe1.jpg" 

im = Image.open(input_folder)

x = [ 344 , 470 , 412 , 342]
y= [ 367 , 278 , 345 , 215]


plt.imshow(im)
plt.plot(x, y , "b*")
plt.show()          