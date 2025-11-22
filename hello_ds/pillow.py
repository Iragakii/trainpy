from PIL import Image 
from imgtool import *
my_dir = "D:/destop/VS/py/hello_ds/testtrain"
imgs = get_image_list(my_dir)




for img in imgs:
    if img:
        img.show()
        print(img.format)
        print(img.size)
        img.close()
 
# duong dan den hinh anh
image_path1 = dir + '/cafe1.jpg'
#print(image_path1)


# mo hinh anh 
img01 = Image.open(image_path1)

# hien thi hinh anh
#img01.show()

# in mot so thong tin 

# in dinh dang
#print("Format:", img01.format)

#in ra size
#print("Size:", img01.size)

#luu anh va chuyen dinh dang

new_img01 = dir + 'new_cafe1.png'
img01.save(new_img01, format='PNG')

# dong tap tin
#img01.close()



#Image.open .show , .format , dir + path , .size , .close ,  .save
