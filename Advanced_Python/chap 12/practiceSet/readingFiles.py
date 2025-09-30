
def readfiles(filename):
    try:
        with open(filename, "r") as f :
            print(f.read())
    except FileNotFoundError:
        print(f"File {filename} is not found ")

readfiles("1.txt")
readfiles("2.txt")
readfiles("3.txt")