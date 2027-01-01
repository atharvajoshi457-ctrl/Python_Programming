import os

def main():
    FileName = input("Entert the name of file : ")
    
    if(os.path.exists(FileName)):
        os.remove(FileName)
        print("File gets deleted")
            
    else:
        print("There is no such files")
        
if __name__ == "__main__":
    main()