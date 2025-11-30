from odoo.tests.common import TransactionCase

class TestLibraryBook(TransactionCase):

    def setUp(self):
        super().setUp()
        self.Book = self.env['library.book']

    def test_create_book(self):
        book = self.Book.create({
            'name': 'Test Book',
            'isbn': '9781234567897',
            'date_published': '2022-01-01',
        })
        self.assertEqual(book.name, 'Test Book')
        self.assertTrue(book.active)

    def test_invalid_isbn(self):
        book = self.Book.create({
            'name': 'Bad ISBN Book',
            'isbn': '123',
        })
        valid = book._check_isbn()
        self.assertFalse(valid)
