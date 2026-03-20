import PIL
import PIL.Image
import math

im = PIL.Image.open(r"C:\Users\user\Documents\SUHAS codes\Python suhas\Projects\img-ascii\Screenshot 2025-05-16 124046.png")
print(im.format, im.size, im.mode)
my_pixels = im.load()
right = ['$', '@', 'B', '%', '8', '&', 'W', 'M', '#', '*', 'o', 'a', 'h', 'k', 'b', 
 'd', 'p', 'q', 'w', 'm', 'Z', 'O', '0', 'Q', 'L', 'C', 'J', 'U', 'Y', 'X', 
 'z', 'c', 'v', 'u', 'n', 'x', 'r', 'j', 'f', 't', '/', '\\', '|', '(', ')', 
 '1', '{', '}', '[', ']', '?', '-', '_', '+', '~', '<', '>', 'i', '!', 'l', 
 'I', ';', ':', ',', '"', '^', '`', "'", '.',' ']

file = open(r"ascii.txt","a")


print(len(right))
for x in range(im.size[0]):
    for y in range(im.size[1]):

        values = (my_pixels[x,y])
        avg = (values[0]+values[1]+values[2])/3

        selected = avg/3.64
        selected = round(selected)

        if selected>=70:
            selected = 69
        
        try:
            file.write(right[selected])
        except:
            print(selected)
    file.write("\n")

        



