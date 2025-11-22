import random
import string 
#fist part of passwr

started__first_letter_password = ["ivanila" , "iragaki" ]
age = ["20" , "17"]

random2  =  random.choice(age)

convert_rd_str = str(random2)

choice2 = random.choice(started__first_letter_password)

join = choice2.join(convert_rd_str)
print(join)

convert_array = list(join)
print(convert_array)

del convert_array[0]
print(convert_array)

joined__string = "".join(str(n) for n in convert_array)
print(joined__string)
 # ...... 
 #for four

started__first_letter_password = ["iragaki" , "ivanila" ]
age1  = ["17" , "20"]
random3  =  random.choice(age1)

convert_rd_str = str(random3)

choice3 = random.choice(started__first_letter_password)

join1 = choice3.join(convert_rd_str)


convert_array1 = list(join1)


del convert_array1[0]


joined__string1 = "".join(str(n) for n in convert_array1)

#second p

dot = "."

#thris part 

def generate_random_string(length):
    characters = string.ascii_letters + string.digits 
    random_text = ''.join(random.choice(characters) for i in range(length))
    return random_text

# Generate a random string of length 15
random_output = generate_random_string(17)
print(random_output)


# combine part 1 2 3 

first_combinme = joined__string + dot + random_output
print(first_combinme)


#part 4 
random_output_2 = generate_random_string(20)
print(random_output_2)

# second time combine 

sec_combine  =  joined__string + dot + random_output + dot + joined__string1 + dot +  random_output_2
print(sec_combine)