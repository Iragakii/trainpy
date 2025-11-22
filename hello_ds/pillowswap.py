from PIL import Image 
from imgtool import *
my_dir = "D:/destop/VS/py/hello_ds/testtrain"
imgs = get_image_list(my_dir)
rotated_dir = "D:/destop/VS/py/hello_ds/testrotated"
transpose_image_dir = "D:/destop/VS/py/hello_ds/transpose_image_dir"

trans_img = get_image_list(transpose_image_dir)

#for img in imgs:
      #rotated_image = img.rotate(180)
      
#for i, img in enumerate(imgs[:6]):       
      #if img is None: # lay ra het
        #continue                       
      #output_path = os.path.join(rotated_dir, f"rotated_{i+1}.jpg")
      #rotated_image.save(output_path)
      #if (rotated_image == rotated_image): 
           #print("rotated") 
           #break                      #break o day chay duy nhat 1 lan 

      #rotated_image.show() 
     # print("save roated img success")


      #transpose

      
     

              
       

for i, img in enumerate(imgs[:9]):
       
      if img is None:
      
        continue        
      transpose_image = img.transpose(Image.Transpose.ROTATE_90)
      transpose_size = transpose_image.size
      print("1" , transpose_size)
      for transi in trans_img:
            if (transi.size == transpose_size):
                   print("2"  , transi.size)
                   print("already exist")
                   break
                 
      
                    
      output_path = os.path.join(transpose_image_dir, f"transpose_image{i+1}.jpg")
      

      transpose_image.save(output_path)
      print("save transpose img success")

    
     
    
             
             
                
      
        
