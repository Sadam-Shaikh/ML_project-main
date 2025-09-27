# Import the simplified MongoDB connection
from .simple_mongo import SimpleMongoIO

# For backward compatibility, alias SimpleMongoIO as MongoIO
MongoIO = SimpleMongoIO