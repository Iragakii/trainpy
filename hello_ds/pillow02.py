from PIL import Image 
from imgtool import *

dir = "D:/destop/VS/py/hello_ds/testtrain"


# duong dan den hinh anh
image_path1 = dir + '/cafe1.jpg'
print(image_path1)
image_path2 = dir + '/cafe2.jpg'
print(image_path2)
image_path3 = dir + '/cafe3.jpg'
print(image_path3)


# mo hinh anh 
img01 = load_image(image_path1)
img02 = load_image(image_path2)
img03 = load_image(image_path3)

#doc anh tu function




# hien thi hinh anh
img01.show()
img02.show()
img03.show()
# in mot so thong tin 

# in dinh dang
print("Format:", img01.format)

#in ra size
print("Size:", img01.size)

#luu anh va chuyen dinh dang

#new_img01 = dir + 'new_cafe1.png'
#img01.save(new_img01, format='PNG')

# dong tap tin
img01.close()



#Image.open .show , .format , dir + path , .size , .close ,  .save
