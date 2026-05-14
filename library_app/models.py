from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship

Base = declarative_base()


class Author(Base):
    __tablename__ = 'authors'
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)


class Book(Base):
    __tablename__ = 'books'
    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    author_id = Column(Integer, ForeignKey('authors.id'))
    year = Column(Integer)
    isbn = Column(String, unique=True)


class Reader(Base):
    __tablename__ = 'readers'
    id = Column(Integer, primary_key=True)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)


class LibraryManager:
    def __init__(self, engine):
        self.engine = engine
        Base.metadata.create_all(engine)
        Session = sessionmaker(bind=engine)
        self.session = Session()

    def add_book(self, title, author_id, year, isbn=None):
        author = self.session.query(Author).get(author_id)
        if not author:
            print(f"Ошибка: автор с id {author_id} не существует")
            return None
        book = Book(title=title, author_id=author_id, year=year, isbn=isbn)
        self.session.add(book)
        self.session.commit()
        print(f"Книга '{title}' добавлена")
        return book

    def get_all_books(self):
        return self.session.query(Book).all()

    def find_book_by_id(self, book_id):
        return self.session.query(Book).get(book_id)

    def update_book(self, book_id, new_title=None, new_year=None, new_isbn=None):
        book = self.session.query(Book).get(book_id)
        if not book:
            print(f"Книга с id {book_id} не найдена")
            return None
        if new_title:
            book.title = new_title
        if new_year:
            book.year = new_year
        if new_isbn:
            book.isbn = new_isbn
        self.session.commit()
        print(f"Книга id {book_id} обновлена")
        return book

    def delete_book(self, book_id):
        book = self.session.query(Book).get(book_id)
        if not book:
            print(f"Книга с id {book_id} не найдена")
            return False
        self.session.delete(book)
        self.session.commit()
        print(f"Книга id {book_id} удалена")
        return True

    def add_reader(self, first_name, last_name, email):
        exists = self.session.query(Reader).filter(Reader.email == email).first()
        if exists:
            print(f"Ошибка: email {email} уже существует")
            return None
        reader = Reader(first_name=first_name, last_name=last_name, email=email)
        self.session.add(reader)
        self.session.commit()
        print(f"Читатель {first_name} {last_name} добавлен")
        return reader

    def get_all_readers(self):
        return self.session.query(Reader).all()

    def find_reader_by_id(self, reader_id):
        return self.session.query(Reader).get(reader_id)

    def update_reader(self, reader_id, new_first_name=None, new_last_name=None, new_email=None):
        reader = self.session.query(Reader).get(reader_id)
        if not reader:
            print(f"Читатель с id {reader_id} не найден")
            return None
        if new_first_name:
            reader.first_name = new_first_name
        if new_last_name:
            reader.last_name = new_last_name
        if new_email:
            exists = self.session.query(Reader).filter(Reader.email == new_email).first()
            if exists and exists.id != reader_id:
                print(f"Ошибка: email {new_email} уже существует")
                return None
            reader.email = new_email
        self.session.commit()
        print(f"Читатель id {reader_id} обновлён")
        return reader

    def delete_reader(self, reader_id):
        reader = self.session.query(Reader).get(reader_id)
        if not reader:
            print(f"Читатель с id {reader_id} не найден")
            return False
        self.session.delete(reader)
        self.session.commit()
        print(f"Читатель id {reader_id} удалён")
        return True