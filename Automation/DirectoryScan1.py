import os

def main():
    DirectoryName = input("Enter the name of Directory : ")
    
    print("Contents of the Directory are : ")
    
    for FolderName,SubFolderName,FileName in os.walk(DirectoryName):
        print("Folder name : ",FolderName)

        for subf in SubFolderName:
            print("Sub Folder Name :",subf)
            
        for fName in FileName:
            print("File Name : ",fName)
    
if __name__ == "__main__":
    main()