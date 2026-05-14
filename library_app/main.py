from sqlalchemy import create_engine
from models import LibraryManager, Author

engine = create_engine('sqlite:///library.db', echo=False)
manager = LibraryManager(engine)

if __name__ == "__main__":
    author1 = Author(name="Лев Толстой")
    author2 = Author(name="Фёдор Достоевский")
    manager.session.add_all([author1, author2])
    manager.session.commit()
    print("Добавлены авторы")

    print("\n--- КНИГИ ---")
    manager.add_book("Война и мир", 1, 1869, "978-5-17-123456-7")
    manager.add_book("Анна Каренина", 1, 1877)
    manager.add_book("Преступление и наказание", 2, 1866)

    print("\nВсе книги:")
    for book in manager.get_all_books():
        print(f"{book.id}. {book.title} (автор id:{book.author_id}, {book.year})")

    print("\nНайти книгу id=2:")
    book = manager.find_book_by_id(2)
    print(book.title if book else "Не найдена")

    print("\nОбновить книгу id=2:")
    manager.update_book(2, new_title="Анна Каренина (ред.)", new_year=1878)

    print("\nУдалить книгу id=3:")
    manager.delete_book(3)

    print("\n--- ЧИТАТЕЛИ ---")
    manager.add_reader("Иван", "Петров", "ivan@mail.ru")
    manager.add_reader("Мария", "Сидорова", "maria@mail.ru")
    manager.add_reader("Пётр", "Иванов", "ivan@mail.ru")

    print("\nВсе читатели:")
    for reader in manager.get_all_readers():
        print(f"{reader.id}. {reader.first_name} {reader.last_name} - {reader.email}")

    print("\nНайти читателя id=1:")
    reader = manager.find_reader_by_id(1)
    print(f"{reader.first_name} {reader.last_name}" if reader else "Не найден")

    print("\nОбновить читателя id=2:")
    manager.update_reader(2, new_first_name="Мария", new_last_name="Волкова", new_email="maria@bk.ru")

    print("\nУдалить читателя id=1:")
    manager.delete_reader(1)

    manager.session.close()