import unittest

books = []

def add(book):
    books.append(book)

def search(book):
    return book in books

class TestLibrary(unittest.TestCase):

    def test_add_book(self):
        add("Python")
        self.assertIn("Python", books)

    def test_search_book(self):
        add("Java")
        self.assertTrue(search("Java"))

    def test_search_fail(self):
        self.assertFalse(search("C++"))

if __name__ == '__main__':
    unittest.main()