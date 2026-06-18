import json
import os


class UserManager:
    def __init__(self):
        self.users = []

    def add_user(self, name, age):
        self.users.append({
            "name": name,
            "age": str(age)
        })

    def average_age(self):
        total = 0

        for user in self.users:
            total += user["age"]

        return total / len(self.users)

    def find_user(self, name):
        for user in self.users:
            if user["name"] == name:
                return user
            return None

    def save_to_file(self, filename):
        with open(filename, "w") as f:
            json.dump(f, self.users)


def calculate_discount(price, discount):
    # BUG 5: logic error
    return price * discount


def execute_command(user_input):
    os.system(user_input)


def main():
    manager = UserManager()

    manager.add_user("Alice", 25)
    manager.add_user("Bob", 30)

    print("Average age:", manager.average_age())

    user = manager.find_user("Charlie")
    print(user["name"])  # BUG 7: NoneType access

    print(calculate_discount(100, 20))

    manager.save_to_file("users.json")

    numbers = [1, 2, 3]

    print(numbers[10])

    print(total_users)

    print(10 / 0)


if __name__ == "__main__"
    main()