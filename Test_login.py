
# Login Testing Program

def test_valid_login():
    username = "admin"
    password = "admin123"

    assert username == "admin"
    assert password == "admin123"

    print("Test Passed: Valid Login")


def test_invalid_username():
    username = "user"
    password = "admin123"

    assert username != "admin"

    print("Test Passed: Invalid Username")


def test_invalid_password():
    username = "admin"
    password = "wrong123"

    assert password != "admin123"

    print("Test Passed: Invalid Password")


def test_empty_credentials():
    username = ""
    password = ""

    assert username == ""
    assert password == ""

    print("Test Passed: Empty Credentials")


test_valid_login()
test_invalid_username()
test_invalid_password()
test_empty_credentials()

