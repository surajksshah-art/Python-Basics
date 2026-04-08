# f = open("demo.txt","a")
# line1=f.readline()
# print(line1)

# line2=f.readline()
# print(line2)

# line3=f.readline()
# print(line3)

# f.write("\nI want to math  by good tutior.")

# f.close()


# f=open("demo.txt","w+")
# # f.write("ABC")
# print(f.read())
# f.write("ABC")
# f.close

with open("practice.txt", "r")as f:
 data=f.read()
new_data=data.replace("java", "python")
print(new_data)

with open("practice.txt", "w")as f:
 f.write(new_data)
