import os

f = open("employees.txt", "w")
f.write("E01, Ketan, AIML\nE02, Harsh, DS\nE03, Amit, IoT\n")
f.close()



print("Original__FIle")
print(open("employees.txt", "r").read())





f = open("employees.txt", "a")
f.write("E04, Rits, CS\nE05, Pih, IT\n")
f.close()




print("Updated__File")
print(open("employees.txt", "r").read())



os.remove("employees.txt")
print("File Exists:", os.path.exists("employees.txt"))