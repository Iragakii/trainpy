
import matplotlib.pyplot as plt 


x = [2.8 , 2.45 ,  2.45 , 2.8]
y = [20, 20 , 12 , 12]


x1 = [2 , 2 , 2.1  , 2.2 , 2.3  , 2.35 , 2.35]
y1 = [25 , 12.5  , 12.1 , 11.8 , 12.5 , 14.5 , 15.8]

plt.plot(x , y , "o-" , label = "data")

plt.plot(x1 , y1 , "ko-" , label = "data")
plt.xlabel("trux")
plt.ylabel("truy")

plt.legend()


plt.show()


