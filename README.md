**LIBRARY MANAGEMENT SYSTEM**
=========================

**OVERVIEW**
--------

A library management sytem is a software system designed to help manage books in the library taking record of the books received and those issued. 

This replaces the manual recording of books in and out of the library and by doing so, efficiency is increased by greater extent.

**INSTALLATION**
------------

1. install latest python 

visit [Link] (https://www.python.org/downloads/) .

2. Check version 

*python --verion*

3. install VS Code Edditor or any other code edditor you wish and confirm all dependancies installed 

4. Clone the project from [link] ()

5. Open the project in the code edditor

6. open terminal and cd to the project directory

7. Run the project

*Python library.py*

**OPERATION**
---------
The project can perform 9 functionalities

1. Add Book
2. View Books
3. Delete Book
4. Update Book
5. Search Book
6. Borrow Book
7. Return Borrowed Book
8. View Borrowed Books
9. Exit program

**Add Book**
You can either add an existing book or a totally new book, adding a new book takes up 5 parameters which are :
* ISBN number
* Title of the book
* Year of publication
* Author of the book
* Number of copies being received

The ISBN number is enforced to a strict 5 charcter value, the title and author are both reiforced to title caseng by the program, and the number of copies is an integer

The added book is saved in the books.csv file

**View Books**
This fuctionality avails all books to you for viewing displayed in a table format

**Delete Book**
A book is removed from the file as per the ISBN number given as a perameter of the delete function

**Update Book**
A book that matches the ISBN number given as a parameter gets updated with new details 

**Search Book**
A book is Searched using either the title or the author of the book to check its avaiability

**Borrow Book**
A book is borrowed if the ISBN given as a parameter matches the ISBN in the file record and all the borrowed books are saved in the borrowed.csv

The book is borrowed against a library registration number of the borrower

**Return Book**
A book is returned as per the ISBN given as a parameter

**View Borrowed Books**

One is able to vies the borrowed books in a table format with rows: Reg_id,ISBN,Title,Copies

**Exit**

This closes the program and ends the application






