from pymongo import MongoClient
from bson.objectid import ObjectId

# Підключення до MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["cats_db"]
collection = db["cats"]

# ----- CREATE -----
def create_cat(name, age, features):
    cat = {"name": name, "age": age, "features": features}
    result = collection.insert_one(cat)
    print(f"✅ Додано кота з id: {result.inserted_id}")

# ----- READ -----
def show_all():
    print("\n🐾 Усі коти:")
    for cat in collection.find():
        print(cat)

def find_by_name(name):
    cat = collection.find_one({"name": name})
    if cat:
        print(f"\nЗнайдено кота: {cat}")
    else:
        print("\n❌ Кота не знайдено.")

# ----- UPDATE -----
def update_age(name, new_age):
    result = collection.update_one({"name": name}, {"$set": {"age": new_age}})
    print("✅ Вік оновлено." if result.modified_count else "❌ Кота не знайдено.")

def add_feature(name, feature):
    result = collection.update_one({"name": name}, {"$push": {"features": feature}})
    print("✅ Характеристика додана." if result.modified_count else "❌ Кота не знайдено.")

# ----- DELETE -----
def delete_by_name(name):
    result = collection.delete_one({"name": name})
    print("✅ Кота видалено." if result.deleted_count else "❌ Кота не знайдено.")

def delete_all():
    count = collection.delete_many({})
    print(f"✅ Видалено {count.deleted_count} записів.")

# ----- Тестові виклики -----
if __name__ == "__main__":
    delete_all()
    create_cat("Barsik", 3, ["рудий", "дає себе гладити"])
    create_cat("Murka", 2, ["сіра", "любить спати"])
    show_all()
    find_by_name("Barsik")
    update_age("Barsik", 4)
    add_feature("Barsik", "ходить у капці")
    show_all()
    delete_by_name("Murka")
    show_all()
