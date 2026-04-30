# List Manipulation

fruits = ['apple', 'banana', 'cherry', 'date']
fruits.append('elderberry')
fruits.remove('banana')
fruits.sort()

print(fruits)

# Dictionary Basics

student = {'name': 'John Doe', 'age': 25, 'major': 'Computer Science'}
student.update([('major', 'Electrical Engineering')])
student['year'] = 'senior'
student.keys()
student.values()

print(student)
print(student.keys())
print(student.values())

# List of Dictionaries

books = []
book1 = {'title': 'Harry Potter', 'author': 'J.K Rowling', 'year': 1997}
book2 = {'title': 'The Inheritance Cycle', 'author': 'Christopher Paolini', 'year': 2001}
book3 = {'title': 'Dragon Keepers', 'author': 'Robbin Hobb', 'year': 2009}

books.append(book1)
books.append(book2)
books.append(book3)

print(books)

print(books[1]['title'])
print(books[2]['year'])

for book in books:
    print(f"Title for one of the books in the list is: {book['title']}")

for book in books:
    print(f"Author for one of the books in the list is: {book['author']}")


courses = {'math': ['Charles', 'Frank', 'Quake'], 'history': ['Walter', 'Patrick', 'Thomas'], 'chemistry': ['Ian', 'Isaac', 'James']}
courses['math'] + ['Robert', 'Yves', 'Matthew', 'Henry', 'Oscar']
courses['history'].pop()
print(courses['chemistry'])
courses['physics'] = ['Edgard', 'Paul', 'Tim', 'Norman']
print(courses)