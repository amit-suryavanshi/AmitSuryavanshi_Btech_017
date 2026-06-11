f = open("report.txt", "w")
f.write("Rahul-85\nPriya-90\nRohan-78\nSneha-92\nAmit-65")
f.close()


try:
    file_ptr = open("report.txt", "r")
    print("List of students having marks > 80:")
    
    for line in file_ptr:
        parts = line.split("-")
        name = parts[0]
        mark = int(parts[1])
        
        if mark > 80:
            print(name)
            
    file_ptr.close()

except FileNotFoundError:
    print("File not found")

finally:
    print("Program is not running")
