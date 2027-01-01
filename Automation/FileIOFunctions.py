import os

def main():
    FileName = input("Entert the name of file : ")
    
    if(os.path.exists(FileName)):
       fobj = open(FileName,"r")
       
       print(fobj.name)
       print(fobj.mode)
       print(fobj.closed)
       
       fobj.close()
       
       print(fobj.close)
            
    else:
        print("There is no such files")
        
if __name__ == "__main__":
    main()