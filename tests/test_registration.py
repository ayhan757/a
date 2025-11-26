import pytest
import sqlite3
import os
from registration.registration import create_db, add_user, authenticate_user, display_users

@pytest.fixture(scope="module")
def setup_database():
    """Testlerden önce veri tabanını oluşturmak ve testlerden sonra temizlemek için kullanılan test düzeneği."""
    create_db()
    yield
    try:
        os.remove('users.db')
    except PermissionError:
        pass

@pytest.fixture
def connection():
    """Test sırasında veri tabanı bağlantısı oluşturur ve testten sonra bağlantıyı kapatır."""
    conn = sqlite3.connect('users.db')
    yield conn
    conn.close()


def test_create_db(setup_database, connection):
    """Veri tabanı ve 'users' tablosunun oluşturulmasını test eder."""
    cursor = connection.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='users';")
    table_exists = cursor.fetchone()
    assert table_exists, "'users' tablosu veri tabanında bulunmalıdır."

def test_add_new_user(setup_database, connection):
    """Yeni bir kullanıcının eklenmesini test eder."""
    add_user('testuser', 'testuser@example.com', 'password123')
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE username='testuser';")
    user = cursor.fetchone()
    assert user, "Kullanıcı veri tabanına eklenmiş olmalıdır."

def test_add_username(setup_database, connection):
    """Var olan bir kullanıcı adıyla kullanıcı eklemeye çalışmayı test etme."""
    add_user("testuser", "tesruser@example.com", "password123")
    x = add_user("testuser", "tesruser@example.com", "password123")
    assert x == False

def test_user_log_in(setup_database, connection):
    """Başarılı kullanıcı doğrulamasını test etme."""
    add_user("testuser", "tesruser@example.com", "password123")
    x = authenticate_user("testuser", "password123")
    assert x == True

def test_none_log_in(setup_database, connection):
    """Var olmayan bir kullanıcıyla doğrulama yapmayı test etme."""
    b = authenticate_user("tsdh", "password12123")
    assert b == False

def test_wrong_password_log_in(setup_database, connection):
    """Yanlış şifreyle doğrulama yapmayı test etme."""
    a = authenticate_user("testuser", "password12123")
    assert a == False

def test_list_true_look(setup_database, connection, capsys):
    add_user("testuser", "tesruser@example.com", "password123")
    display_users()
    captured = capsys.readouterr()
    assert "testuser" in captured.out

def test_true_email_look(setup_database, connection):
    z = add_user("testuser1", "tesruse1example.com", "password1234")
    assert z == False

def test_password_len(setup_database, connection):
    x = add_user("testuse112r", "tesruser112@example.com", "passwor")
    assert x == False

def test_email_com(setup_database, connection):
    y = add_user("testuseridk", "tesruserexample", "password1")
    assert y == False
# İşte yazabileceğiniz bazı testler:
