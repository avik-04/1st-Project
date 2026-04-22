
books=[]
issued_books=[]
def add_book():
    name=input("Enter the name of the book: ")
    books.append(name)
    print(name,"is added succesfully")

def show_books():
    if len(books)==0:
        print("No Books Available")
    else:
        print("Avialable Books")
        for b in books:
            print(b)

def issue_book():
    if len(books)==0:
        print("No Books Available")
        return
    else:
        show_books()
        name=input("Enter The Book name you want to issue: ")
        if name in books:
           issued_books.append(name)
           books.remove(name)
           print(name,"issued")
        else:
            print(name,"is not available")
def return_book():
    name=input("Enter the name of the book you want to return: ")
    if name in issued_books:
        issued_books.remove(name)
        books.append(name)
        print(name,"book returned")
    else:
        print(name,"Book was not issued!")
        


def library():
    while True:
        print("Menu")
        print("1. Add Book")
        print("2. Show Book")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Exit")

        choice=int(input("Enter ypur choice: "))
        if choice==1:
            add_book()
        elif choice==2:
            show_books()
        elif choice==3:
            issue_book()
        elif choice==4:
            return_book()
        elif choice==5:
            print("Thank You!!")
            break
library()


