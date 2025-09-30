f = open("Demo2.txt","w") #Write in demo2 file
data  = f.write("I am exploring the AI field") #This txt goes in Demo2 txt file
f.close() # file colsed

f = open("Demo2.txt","a") #Append the text in demo2 file
data = f.write("\n I am a AI engineer")