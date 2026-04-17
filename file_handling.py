'''
name=input("enter the name:")
DOB=input("enter the dob:")
address=input("enter the address:")
print(f"name:{name} \n DOB:{DOB} \n address:{address

'''
'''
file=open("demo.txt","r")
text=file.read()
print(text)
#print(file.read())
#file.close()


file=open("demo.txt","r")
print(file.read())
file.close()
'''
'''

# read line by line(read line by method)

file=open("demo.txt","r")
print(file.readline())#readline
print(file.readline())
file.close()
print("-------------")
#2
file=open("demo.txt","r")
text1=file.readline()
text2=file.readline()
text3=file.readline()
text4=file.readline()

print(text1)
print(text2)
print(text3)
print(text4)

file.close()
print("_----")

file=open("demo.txt","r")
text=file.readlines()#readlines will give all the lines within the list
print(text)
print(type(text))

print("----")'''
"""
file=open("demo2.txt","w")
file.write("hello.........")
file.close()
print("File written successfully")


# read the file with any extension
#read
file=open("demooo.py","r")
print(file.read())
file.close()

#write
file=open("demooo.py","w")
file.write("i am rachana ")
file.close()
print("write already")
print("-------------")

file=open("demo.txt","w")
file.write("donald trumph")
file.close()

# append the text without dlt the previous textt in the file using "a"
file=open("demo.txt","a")
file.write("\n donald trumph")
file.close()"""
"""
# create a file using 'x'
file=open("myfile.txt","x")
file.close()

"""
 # with out closeing code it automatically close the file 
with open("demo.txt","r") as file:
    text=file.read()
    print(text)
          















