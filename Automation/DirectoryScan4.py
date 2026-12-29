import os

def DirectoryScanner(DirectoryName = "Marvellous"):
    
    Ret = os.path.exists(DirectoryName)
    
    if(Ret == False):
        print("There is no such Directory")
        return
    
    Ret = os.path.isdir(DirectoryName)
    
    if(Ret == False):
        print("Unable to scan as it is not a Directory ")
        return
    
    print("Contents of the Directory are : ")
    
    for FolderName,SubFolderName,FileName in os.walk(DirectoryName):
        print("Folder name : ",FolderName)

        for subf in SubFolderName:
            print("Sub Folder Name :",subf)
            
        for fName in FileName:
            print("File Name : ",fName)

def main():
    DirectoryName = input("Enter the name of Directory : ")
    
    DirectoryScanner(DirectoryName)
    
if __name__ == "__main__":
    main()