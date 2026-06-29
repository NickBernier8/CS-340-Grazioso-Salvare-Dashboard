from pymongo import MongoClient 
from bson.objectid import ObjectId 

class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """ 

    def __init__(self, USER, PASS):
        HOST = 'localhost' 
        PORT = 27017 
        DB = 'aac' 
        COL = 'animals' 
        # 
        # Initialize Connection 
        # 
        self.client = MongoClient(
            'mongodb://%s:%s@%s:%d/?authSource=admin' % 
            (USER,PASS,HOST,PORT)
        ) 
        self.database = self.client['%s' % (DB)] 
        self.collection = self.database['%s' % (COL)] 

    # Create a method to return the next available record number for use in the create method
            
    # Complete this create method to implement the C in CRUD. 
    def create(self, data):
        if data is not None:
            try:
                self.collection.insert_one(data)  # data should be dictionary
                return True
            except Exception as e:
                print("Insert failed:", e)
                return False
        else: 
            raise Exception("Nothing to save, because data parameter is empty") 

    def read(self, query):
        try:
            data = self.collection.find(query)
            return list(data)
        except Exception as e:
            print("Read failed:", e)
            return []
    
    #Update method
    def update(self, query, new_values):
        try:
            result = self.collection.update_many(
                query,
                {"$set": new_values}
            )
            return result.modified_count
        except Exception as e:
            print("Update failed:", e)
            return 0
        
    #Delete method
    def delete(self, query):
        try: 
            result = self.collection.delete_many(query)
            return result.deleted_count
        except Exception as e:
            print("Delete failed:", e)
            return 0