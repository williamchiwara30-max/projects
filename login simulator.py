def login():
    data = {"william": "1234", "user1": "pass"}
    name = input("Enter name: ")
    password = input("Enter password: ")
    if name in data and data[name] == password:
        print(f"Success! welcome william {name}.")
    else:
        print(f"Login failed try again {name}.")
login()








