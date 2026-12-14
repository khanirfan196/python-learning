

class DatabaseConnection:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super(DatabaseConnection, cls).__new__(cls, *args, **kwargs)
        return cls._instance

    def connect(self):
        print("Connecting to the database...")

# Example usage
db1 = DatabaseConnection()
db2 = DatabaseConnection()

print(db1 is db2)  # True, both are the same instance
db1.connect()
db2.connect()

