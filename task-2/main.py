from pymongo import MongoClient
from pymongo.errors import PyMongoError

def get_collection():
    try:
        client = MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=3000)
        client.admin.command("ping")  # швидка перевірка
        db = client["cats_db"]
        return db["cats"]
    except PyMongoError as e:
        print(f"❌ Помилка підключення до MongoDB: {e}")
        raise

collection = get_collection()

# ----- CREATE -----
def create_cat(name, age, features):
    try:
        cat = {"name": name, "age": age, "features": list(features or [])}
        result = collection.insert_one(cat)
        print(f"✅ Додано кота з id: {result.inserted_id}")
    except PyMongoError as e:
        print(f"❌ Помилка створення: {e}")

# ----- READ -----
def show_all():
    try:
        print("\n🐾 Усі коти:")
        for cat in collection.find():
            print(cat)
    except PyMongoError as e:
        print(f"❌ Помилка читання: {e}")

def find_by_name(name):
    try:
        cat = collection.find_one({"name": name})
        if cat:
            print(f"\nЗнайдено кота: {cat}")
        else:
            print("\nℹ️ Кота не знайдено.")
    except PyMongoError as e:
        print(f"❌ Помилка пошуку: {e}")

# ----- UPDATE -----
def update_age(name, new_age):
    try:
        result = collection.update_one({"name": name}, {"$set": {"age": new_age}})
        if result.matched_count == 0:
            print("ℹ️ Кота з таким ім’ям не знайдено.")
        elif result.modified_count == 0:
            print("ℹ️ Вік уже такий самий — змін не внесено.")
        else:
            print("✅ Вік оновлено.")
    except PyMongoError as e:
        print(f"❌ Помилка оновлення віку: {e}")

def add_feature(name, feature):
    try:
        # $addToSet, щоб уникнути дублікатів
        result = collection.update_one({"name": name}, {"$addToSet": {"features": feature}})
        if result.matched_count == 0:
            print("ℹ️ Кота з таким ім’ям не знайдено.")
        elif result.modified_count == 0:
            print("ℹ️ Така характеристика вже існує.")
        else:
            print("✅ Характеристику додано.")
    except PyMongoError as e:
        print(f"❌ Помилка додавання характеристики: {e}")

# ----- DELETE -----
def delete_by_name(name):
    try:
        result = collection.delete_one({"name": name})
        if result.deleted_count == 0:
            print("ℹ️ Видаляти нічого — запис не знайдено.")
        else:
            print("✅ Кота видалено.")
    except PyMongoError as e:
        print(f"❌ Помилка видалення: {e}")

def delete_all():
    try:
        result = collection.delete_many({})
        print(f"✅ Видалено {result.deleted_count} запис(ів).")
    except PyMongoError as e:
        print(f"❌ Помилка масового видалення: {e}")

# ----- Тестові виклики -----
if __name__ == "__main__":
    delete_all()
    create_cat("Barsik", 3, ["рудий", "дає себе гладити"])
    create_cat("Murka", 2, ["сіра", "любить спати"])
    show_all()
    find_by_name("Barsik")
    update_age("Barsik", 4)
    add_feature("Barsik", "ходить у капці")
    add_feature("Barsik", "ходить у капці")  # перевірка на дубль
    show_all()
    delete_by_name("Murka")
    show_all()
