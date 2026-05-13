#project - CRUD operations
"""try
   except"""
   
from pathlib import Path
def readfileandfolder():
 try:
     p = Path("")
     items = list(p.rglob('*'))
     for index,file in enumerate(items):
       print(f"{index} - {file}")
 except Exception as e:
    print(e)
def create_file():
 try:
    readfileandfolder()
    file_name = input("enter name of your file:")
    p = Path(file_name)
    if p.exists():
        print("file already exists")
    else:
        with open(file_name,"w") as file:
            content = input("enter your file content:")
            file.write(content)
            print("file added!")
 except Exception as e:
     print(e)          
def read_file():
 try:
    readfileandfolder()
    file_name = input("enter name of ypur file")
    p = Path(file_name)
    if p.exists():
        with open(file_name,"r") as file:
            print(file.read())
    else:
        print("file not found!")
 except Exception as e:
     print(e)
def update_file():
    try:
        readfileandfolder()
        file_name = input("enter name of your file")
        p = Path(file_name)
        if p.exists():
            print("press 1 to overwrite the content")
            print("press 2 to append the content")
            option = int(input("enter your choice for updating a file:"))
            if option == 1:
                with open(file_name,"w") as file:
                    content = input("enter your content")
                    file.write(content)
                    print("content changed")
            elif option == 2:
                with open(file_name,"a") as file:
                    content = input("enter your content:")
                    file.write(content)
                    print("content changed")
            else:
                print("invalid input")
        else:
            print("file does not exists!")
    except Exception as e:
        print(e)
def delete_file():
    try:
        readfileandfolder()
        file_name = input("enter name of your file:")
        p = Path(file_name)
        if p.exists():
            os.remove(p) # os is removing path of that file compeletely from the system.
            print("file deleted")
        else:
            print("file does not exists!")
    except Exception as e:
        print(e)
def rename_file():
    readfileandfolder()
    file_name = input("enter name of your of file:")
    p = Path(file_name)
    if p.exists():
        new_file = input("enter new name of your file:")
        p.rename(new_file)
        print("file renamed !")
    else:
        print("file not found")

def create_folder():
    readfileandfolder()
    folder_name = input("enter name of your folder:")
    p = Path(folder_name)
    if p.exists():
        print("folder already exists")
    else:
        p.mkdir()
        print("folder created!")

def delete_folder():
    readfileandfolder()
    folder_name = input("enter name of your folder:")
    p = Path(folder_name)
    if p.exists():
        p.rmdir()
        print("folder deleted")
    else:
    
        print("folder not found")
def create_file_in_folder():
    folder_name = input("enter name of your folder:")
    file_name = input("enter name of your file:")
    p = Path(folder_name/file_name)
    if p.exists():
        print("file already exisits")
    else:
        pass


while True:
 print("press 1 for creating a file")
 print("press 2 for reading a file")
 print("press 3 for updating a file")
 print("press 4 for deleting a file")
 print("press 5 for renaming a file")
 print("press 6 for creating a folder")
 print("press 7 for deleting a folder")
 print("press 0 for existing")

 option = int(input("enter your choice:"))
 if option ==1:
  create_file()

 if option == 2:
    read_file()

 if option == 3:
    update_file()

 if option == 4:
    delete_file()

 if option == 5:
     rename_file()

 if option == 6:
     create_folder()

 if option == 7:
     delete_folder()

 if option == 0:
    break
 


