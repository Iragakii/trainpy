import matplotlib.pyplot as plt 


x = ["A" , "B" , "C" , "D"]
y= [10 , 50 , 20 , 20]

plt.pie(y ,labels= x , autopct="%1.1f%%") # 1st 1 = somevalue ,   .1 = somevalue , end join%

plt.show()