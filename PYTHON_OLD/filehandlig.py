from pathlib import Path
import os

def readdileandfolder():
    base = Path(".")
    items = list(base.rglob("*"))
    for i, item in enumerate(items, start=1):
        print(f"{i}. {item}")

def createfile():
    try:
        readdileandfolder()
        name = input("please tell your file name: ").strip()
        p = Path(name)

        if p.exists():
            print("file already exists")
            return

        with open(p, "w", encoding="utf-8") as fs:
            data = input("what u want to write in this file: ")
            fs.write(data)

        print("FILE CREATED SUCCESSFULLY")

    except Exception as err:
        print(f"an error occurred: {err}")

def updatefile():
    try:
        readdileandfolder()
        name = input("tell which file u want to update: ").strip()
        p = Path(name)

        if not (p.exists() and p.is_file()):
            print("no such file exists")
            return

        print("press 1 for change the name of ur file")
        print("press 2 for overwriting the data of ur file")
        print("press 3 for appending some content in ur file")
        res = int(input("tell ur response: "))

        if res == 1:
            name2 = input("tell ur new file name: ").strip()
            p2 = Path(name2)
            p.rename(p2)
            print("renamed successfully")

        elif res == 2:
            with open(p, "w", encoding="utf-8") as fs:
                data = input("tell what u want to write (overwrite): ")
                fs.write(data)
            print("overwritten successfully")

        elif res == 3:
            with open(p, "a", encoding="utf-8") as fs:
                data = input("tell what u want to append: ")
                fs.write("\n" + data)
            print("appended successfully")

        else:
            print("invalid choice")

    except Exception as err:
        print(f"an error occurred: {err}")

def deletefile():
    try:
        readdileandfolder()
        name = input("which file u want to delete: ").strip()
        p = Path(name)

        if p.exists() and p.is_file():
            os.remove(p)
            print("file removed successfully")
        else:
            print("no such file exists")

    except Exception as err:
        print(f"an error occurred: {err}")

def readfile():
    try:
        readdileandfolder()
        name = input("which file u want to read: ").strip()
        p = Path(name)

        if p.exists() and p.is_file():
            with open(p, "r", encoding="utf-8") as fs:
                print(fs.read())
        else:
            print("no such file exists")

    except Exception as err:
        print(f"an error occurred: {err}")

print("press 1 for creating a file")
print("press 2 for reading a file")
print("press 3 for updating a file")
print("press 4 for deleting a file")

check = int(input("please tell ur response: "))

if check == 1:
    createfile()
elif check == 2:
    readfile()
elif check == 3:
    updatefile()
elif check == 4:
    deletefile()
else:
    print("invalid option")
