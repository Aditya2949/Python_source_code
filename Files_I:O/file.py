f = open("Demo.txt","r") # Ye abhi same folder me file hai iss liye humne Demo.txt likha varna hum isska path cody kar ke likhte ex :/Users/aditya/Desktop/Python/Files_I:O/demo.txt
data = f.read() #reads files data by using .read() function
print(data)
print(type(data))
f.close()


f = open("Demo.txt","r")
# data = f.read(5) #ye sirf 5 characters hie read karega including spaces
# print(data)
data = f.readline() # read line one line
print(data)