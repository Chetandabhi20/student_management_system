#"fastapi" is lirariy and "FastAPI" is class inside the librariy.
from fastapi import FastAPI
#it is libariry for database connectivity.
import psycopg2  # pyright: ignore[reportMissingModuleSource]


#Creating "app" object of FastAPI class.
app = FastAPI()

connection = psycopg2.connect(
    host = 'localhost',
    port = '5432',
    database = 'postgres',
    user = 'postgres',
    password = 'postgres'
)



# @app.get('/users')
# def get_users():
#     return { 'message' : 'Welcome' }

# creating api endpoint and name of endpoint is "/studnets" and it is using "GET" method.
# this api return all studnets.
@app.get('/students')
def get_all_students():
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM students')
    rows = cursor.fetchall()
    # print(rows)  #[(102, 'Elon', 'React'), (101, 'Steve Jobs', 'AI')]
    result = []
    for row in rows:        # for 1st iteratoin row -->(102, 'Elon', 'React')  #for 2nd iteratoin row -->(101, 'Steve Jobs', 'AI')
        result.append({         #conversion is required because the database return the list of tuples.
            'id' : row[0],      #this for is converting the tuple data into dictonary because tuple is not cometable with json.   
            'name': row[1],     #also it will appned the converted dictonary into result list.
            'course':row[2]
        })
    cursor.close()
    return result
    # expected from of ouput: [{'id':102,'name':'Elon','course':'React'},{}]


#creating endpoint to get single student data
@app.get('/students/{id}')
def get_single_student(id: int):  #": int" is converting id into integer and also handle the exceptions.
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM students WHERE id=%s',(id,))
    row = cursor.fetchone()
    cursor.close()
    return {
        'id':row[0],
        'name':row[1],
        'course':row[2]
    }
    