import pymongo
import json
client = pymongo.MongoClient("localhost", 27017)
db = client.winston
tims = db.tims
with open("example_tim_data.json") as f:
    data = json.load(f)
tims.insert_many(data)
collection = tims.find()
print(collection)