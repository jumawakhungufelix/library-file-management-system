import csv
import os
from pathlib import Path
class Library:
    def __init__(self,name):
        self.name = name
        
    def __str__(self):
        return f'{self.name}'
    def view_books(self,name):
        with open('books.csv', 'r') as f:
                reader = csv.DictReader(f)
                print('='*50)
                print(f'{name} LIBRARY MANAGEMENT SYTEM')
                print('='*50)
                print(f'|| {'ISBN':<7} {'|':<3} {'Title':<20} {'|':<3} {'Copies':<5} ||')
                print(f'||{'-'*45}||')
                for row in reader:
                    
                    
                        print(f'|| {row['ISBN']:<7} {'|':<3} {row['Title']:<20} {'|':<3} {row['Copies']:<5}  ||')
                        
                print('='*50)
                print('-'*10, 'Promoting reserch and inovation', '-'*10)
                        
    def add_book(self):
        
                        
        

        
        file_exists = os.path.exists('books.csv') and os.path.getsize('books.csv') > 0
        print('1. Add New Batch')
        print('2. Add Existing Batch')
        choice = int(input('Enter Selection: '))
        
        if choice == 1:
            ISBN = input('Enter ISBN (KB001): ').strip()
            
            if len(ISBN) != 5:
                print('ISBN must be 5 digit')
            else:
                title = input('Enter Title (eg: Principles Of Governing): ').strip().title()
                author = input('Enter Author (eg: Marting Luther king): ').strip().title()
                year = input('Enter year of publication (DD/MM/YYYY): ').strip()
                copies = int(input('Enter number of copies (eg: 0): '))
    

                if file_exists:
                    with open('books.csv','r') as f:
                        reader = csv.DictReader(f)
                        for row in reader:
                            if ISBN == row['ISBN'] or len(ISBN) != 5:
                                print (f'book ISBN: {row['ISBN']} with title {row['Title']}  Exists!! cant add {title} ISBN: {ISBN}')
                                return
                            
            
                with open('books.csv', 'a', newline = '') as f:
                        writer = csv.writer(f)
                        if not file_exists :
                            writer.writerow(['ISBN','Title','Author','Year','Copies'])
                            
                        writer.writerow([ISBN,title.title(),author.lower(),year,copies])
                        print('Book added seccessfully')
                        
        elif choice == 2:
            ISBN = input('Enter ISBN (KB001): ').strip()
                        
            if len(ISBN) != 5:
                print('ISBN must be 5 digit')
            else:
                
                copies = int(input('Enter number of copies (eg: 0): '))
            books_record = []
            if file_exists:
                with open('books.csv','r') as f:
                    reader = csv.DictReader(f)
                    for row in reader:
                        book = {
                            'ISBN': row['ISBN'],
                            'Title': row['Title'],
                            'Author': row['Author'],
                            'Year': row['Year'],
                            'Copies': row['Copies']
                        }
                        books_record.append(book)
                        
                        if ISBN == row['ISBN'] or len(ISBN) != 5:
                            print (f'book ISBN: {row['ISBN']} with title {row['Title']}  found')
                            
                        
            for i in books_record:
                if ISBN == i['ISBN']:
                    i['Copies'] = str(int(i['Copies']) + int(copies))
            with open('books.csv', 'w', newline = '') as f:
                    writer = csv.writer(f)
                    
                    writer.writerow(['ISBN','Title','Author','Year','Copies'])
                        
                    for i in books_record:
                        
                        writer.writerow([i['ISBN'],i['Title'].title(),i['Author'].title(),i['Year'],i['Copies']])
            print('Book added seccessfully')
                
    def search_book(self):
        while True:
            with open ('books.csv', 'r') as f:
                reader = csv.DictReader(f)
                print('1. Search By Title')
                print('2. Search by Author')
                print('3. Back')
                choice = int(input('Enter option: '))
                if choice == 1:
                    bk_title = input('Enter book title: ').lower()
                
                    
                    found_book = []
                    for row in reader:
                        if row['Title'] == bk_title:
                            found_book.append(row['Title'])
                            
                            
                    if not found_book:
                        print('Book title not found')
                        return
                    print(f'book found {found_book[0]}')
                    
                elif choice == 2:
                    bk_author = input('Enter author: ').lower()
                    found_book = []
                    for row in reader:
                        if row['Author'] == bk_author:
                            found_book.append(row['Author'])
                    if not found_book:
                        print('Book author not found')
                        return
                    print(f'book found {found_book[0]}')
                    
                elif choice == 3:
                    break
                
                else:
                    print('Invalid input!!')
                    
                
    def update_book(self,ISBN):
        book_records = []
        ISBN_records = []
        with open('books.csv', 'r') as f:
            reader = csv.DictReader(f)
            
            for row in reader:
                
                
                book = {
                    'ISBN': row['ISBN'],
                    'Title':row['Title'],
                    'Author': row['Author'],
                    'Year': row['Year'],
                    'Copies': row['Copies'],
                }
                
            
                book_records.append(book)
                ISBN_records.append(row['ISBN'])
                
            for i in ISBN_records:
                if ISBN not in ISBN_records:
                    print(f'ISBN: {ISBN} old ISBN: {i}')
                    print('Book not found!!')
                    return
                
        with open('books.csv', 'w', newline='') as file:
            writer = csv.writer(file)
            
            new_ISBN = input('Enter new ISBN: ').strip()
            new_title = input('Enter new title: ').strip().title()
            new_author = input('Enter new author: ').strip().title()
            new_year= input('Enter new year: ').strip()
            new_copies = int(input('Enter new copies: '))
            
            for i in book_records:
                if ISBN == i['ISBN']:
                    i['ISBN'] = new_ISBN
                    i['Title'] = new_title
                    i['Author'] = new_author
                    i['Year'] = new_year
                    i['Copies'] = new_copies
            writer.writerow(['ISBN','Title','Author','Year','Copies'])       
            for j in book_records:
                writer.writerow([j['ISBN'],j['Title'],j['Author'],j['Year'],j['Copies']])
                
            print('Update successfull!!')
            
                
    def delete_book(self,ISBN):
        book_records = []
        ISBN_records = []
        with open('Books.csv', 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                book = {
                    'ISBN' : row['ISBN'],
                    'Title': row['Title'],
                    'Author': row['Author'],
                    'Year': row['Year'],
                    'Copies': row['Copies']
                }
                book_records.append(book)
                ISBN_records.append(row['ISBN'])
             
        for i in book_records:
            if ISBN not in ISBN_records:
                print('Book not found')
                return
        

        
        with open('books.csv', 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['ISBN','Title','Author','Year','Copies'])
            updated_records = [book for book in book_records if book['ISBN'] != ISBN]
            for i in updated_records:
               
                   
                writer.writerow([i['ISBN'], i['Title'], i['Author'],i['Year'],i['Copies']])
            print(f'{ISBN} successully deleted')
            
    def borrow_book(self,Title):
        file_exists = os.path.exists('borrowed.csv') and os.path.getsize('borrowed.csv') > 0
        book_records = []
        borrowed_books = []
        check_title = []
        with open('books.csv', 'r') as f:
            reader = csv.DictReader(f)
            copies = int(input('Enter the number of copies: '))
            reg_id = input('Enter Registration ID: ')
            
            for row in reader:
               
                check_title.append(row['Title'])
               
                if Title == row['Title']:
                   
                    row['Copies'] = str(int(row['Copies'])- copies)
                    
                    
                    borrowed_book = {
                        'Reg_id': reg_id,
                         'ISBN': row['ISBN'],
                        'Title': row['Title'],
                        'Author': row['Author'],
                        'Year': row['Year'],
                        'Copies': copies
                        
    
                    }
                    borrowed_books.append(borrowed_book)
             
                book = {
                        'ISBN': row['ISBN'],
                        'Title': row['Title'],
                        'Author': row['Author'],
                        'Year': row['Year'],
                        'Copies': row['Copies']
                        
                        }
                
                book_records.append(book)
            if Title not in check_title:
                print('Book not found!!') 
                return  
               
            if not borrowed_books:
                return 'Borrow unsuccessfull!!'
            print(f'Book {Title} borrowed successfully')
            
        with open ('books.csv', 'w', newline='') as file:
            writer = csv.writer(file)
          
            writer.writerow(['ISBN','Title','Author','Year','Copies'])
           
            for i in book_records:
                writer.writerow([i['ISBN'],i['Title'],i['Author'],i['Year'],i['Copies']])
                
        with open('borrowed.csv', 'a', newline='') as f:
            writer= csv.writer(f)
            if not file_exists:
                writer.writerow(['Reg_id','ISBN','Title','Author','Year','Copies'])
           
            for i in borrowed_books:
                writer.writerow([i['Reg_id'],i['ISBN'],i['Title'],i['Author'],i['Year'],i['Copies']])
    def return_borrowed(self,Reg_id,Title):
   
        books_record = []
        found_book = []
        
        books_list = []
        
        with open('borrowed.csv', 'r') as f:
            reader = csv.DictReader(f)
            
            for row in reader:
                book= {
                    'Reg_id': row['Reg_id'],
                    'ISBN': row['ISBN'],
                    'Title': row['Title'],
                    'Author': row['Author'],
                    'Year': row['Year'],
                    'Copies': row['Copies'],
                }
                books_record.append(book)
                if Reg_id == row['Reg_id'] and Title == row['Title']:
                    found_book.append(book)
            if not found_book:
                print('Book not availvale in teh borrowed list')
                return
            
            
        with open ('books.csv', 'r') as file:
            reader = csv.DictReader(file)
            
            for row in reader:
                book = {
                    'ISBN': row['ISBN'],
                    'Title': row['Title'],
                    'Author': row['Author'],
                    'Year': row['Year'],
                    'Copies': row['Copies'],
                }
                
                books_list.append(book)
                
        
        
        bor_book = ''
        for i in books_list:
            if Title == i['Title']:
                bor_book = i['Copies']
        for i in books_list:
            if Title ==i['Title']:
                i['Copies'] = str(int(i['Copies']) + int(bor_book))
        print('totak books: ', bor_book)
        with open('books.csv', 'w', newline='') as myfile:
            writer = csv.writer(myfile)
 
            writer.writerow(['ISBN','Title','Author','Year','Copies'])
                
            for i in books_list:
                writer.writerow([i['ISBN'], i['Title'],i['Author'], i['Year'], i['Copies']])
                
        with open('borrowed.csv', 'w', newline='') as borrowed:
            writer = csv.writer(borrowed)
            
            writer.writerow(['Reg_id','ISBN','Title','Author','Year','Copies'])
            updated_records = [book for book in books_record if book['Reg_id'] != Reg_id]
            for i in updated_records:
                writer.writerow([i['Reg_id'],i['ISBN'],i['Title'],i['Author'],i['Year'],i['Copies']])
                
            
        print('Book Returned successully')      
    def view_borrowed_books(self):
        with open('borrowed.csv', 'r') as f:
            reader = csv.DictReader(f)
        
            print('='*58)
            print(f'{name}LIBRARY MANAGEMENT SYTEM')
            print('='*58)
            print(f'||{'Reg_id':<5} {'|':<2} {'ISBN':<7} {'|':<3} {'Title':<20} {'|':<3} {'Copies':<5} ||')
            print(f'||{'-'*54}||')
            for row in reader:
                
                
                    print(f'||{row['Reg_id']:<5} {'|':<3} {row['ISBN']:<7} {'|':<3} {row['Title']:<20} {'|':<3} {row['Copies']:<5}  ||')
                    
            print('='*58)
                    
         
try: 
   
    while True:
        name =  'Harambee'.upper()
        library = Library(name)
        print('='*50)
       
        print(f'   {name} SYSTEM ')
        print('='*50)
        print('1. Add Book')
        print('2. View Books')
        print('3. search Book')
        print('4. update book')
        print('5. delete book')
        print('6. borrow book')
        print('7. view borrowed books')
        print('8. Return Borrowed book')
        print('10. Exit')
        print('-'*10, 'Be Empowered to Research and Discover','-'*10)
        
        try:
            option = int(input('Enter option: '))
            
            if option == 1:
            
                    library.add_book()
                    
            elif option == 2:
                            
                library.view_books(name)
                
            elif option == 3:
                library.search_book()
                
            elif option == 4:
                ISBN = input('Enter ISBN: ')
                library.update_book(ISBN)
            elif option == 5:
                ISBN = input('Enter ISBN to delete: ')
                library.delete_book(ISBN)
            elif option == 6:
                Title = input('Enter Title of the book: ').title()
                library.borrow_book(Title)
            elif option == 7:
                library.view_borrowed_books()
                
            elif option == 8:
                reg_no = input('Enter Registration ID: ')
                title = input('Enter title: ').title()
                library.return_borrowed(reg_no,title)
                
            elif option == 10:
                break
            else:
                print(f'Invalid input {option}')
                
        except Exception as e:
            print(f'Error {e}')

except Exception as e:
    print(f'Error {e}')