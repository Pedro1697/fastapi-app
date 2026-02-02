from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

#Create the location of the db on our fastapi app
SQLALCHEMY_DATABASE_URL = 'sqlite:///./todos.db'


#connect_args are the arguments that we pass to our create engine to allows to find a connection to our db 
# 'check_same_thread':False allows sql to find only one thread to communicate with it
#assume that each thread will handle independate request 
engine = create_engine(SQLALCHEMY_DATABASE_URL,connect_args={'check_same_thread':False})

##if we want our session local (as we are going to be using in our app) we want to bind to the engine that 
# we just created and we want to make sure that our auto commits and auto flushes are false or the db
# transactions are going to try to do something automatically 
#and we want to be fully control of everything our database will do in the future
SessionLocal = sessionmaker(autocommit=False,autoflush=False,bind=engine)


Base = declarative_base()


