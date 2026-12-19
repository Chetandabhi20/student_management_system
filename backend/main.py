#"fastapi" is lirariy and "FastAPI" is class inside the librariy.
from fastapi import FastAPI,HTTPException
#it is libariry for database connectivity.
import psycopg2  # pyright: ignore[reportMissingModuleSource]

from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os

load_dotenv()

#Creating "app" object of FastAPI class.
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# connection = psycopg2.connect(
#     host = 'localhost',
#     port = '5432',
#     database = 'postgres',
#     user = 'postgres',
#     password = 'postgres'
# )

connection = psycopg2.connect(os.getenv('POSTGRES_URL'))

class Students(BaseModel):
    id: int = None
    name: str = None
    course: str = None



# @app.get('/users')
# def get_users():
#     return { 'message' : 'Welcome' }

# creating api endpoint and name of endpoint is "/studnets" and it is using "GET" method.
# this api return all studnets.
#get all students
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
    try:
        cursor = connection.cursor()
        cursor.execute('SELECT * FROM students WHERE id=%s',(id,))
        row = cursor.fetchone()
        cursor.close()
        return {
            'id':row[0],
            'name':row[1],
            'course':row[2]
        }
    except:
        raise HTTPException(status_code=404, detail='ID not found')

# Ceating Student Record
@app.post('/students')
def create_student_record(student: Students):
    try:
        cursor = connection.cursor()
        cursor.execute('INSERT INTO students VALUES(%s,%s,%s)',(student.id,student.name,student.course))
        connection.commit()
        cursor.close()
        raise HTTPException(status_code=201,detail='Student Record Successfully Created!')
    except psycopg2.IntegrityError:
        connection.rollback()
        raise HTTPException(status_code=400,detail='Student id already Exist')


#Updateing full Student record
@app.put('/students/{id}')
def update_student_record(id: int,student: Students):
    try:
        cursor = connection.cursor()
        cursor.execute('UPDATE students SET id=%s, name=%s,course=%s WHERE id=%s',(student.id,student.name,student.course,id))
        if(cursor.rowcount == 0):
            cursor.close()
            raise HTTPException(status_code=404,detail='Invalid Id')
        connection.commit()
        cursor.close()
        raise HTTPException(status_code=200,detail='Student Record Successfully updated!')
    except psycopg2.IntegrityError:
        raise HTTPException(status_code=400, detail='New ID already present')


#partial update
@app.patch('/students/{id}')
def update_student_record_partially(id: int,student: Students):
    try:
        cursor = connection.cursor()
        if(student.id != None):
            cursor.execute('UPDATE students SET id=%s WHERE id=%s',(student.id,id))
        if(student.name != None):
            cursor.execute('UPDATE students SET name=%s WHERE id=%s',(student.name,id))
        if(student.course != None):
            cursor.execute('UPDATE students SET course=%s WHERE id=%s',(student.course,id))
        if(cursor.rowcount == 0):
            cursor.close()
            raise HTTPException(status_code=404,detail='Invalid Id')
        connection.commit()
        cursor.close()
        raise HTTPException(status_code=200,detail='Student Record Successfully updated!')
    except psycopg2.IntegrityError:
        raise HTTPException(status_code=400, detail='New ID already present')


#Delete student record
@app.delete('/students/{id}')
def delete_student_record(id: int):
    cursor = connection.cursor()
    cursor.execute('DELETE FROM students WHERE id=%s',(id,))
    connection.commit()
    if(cursor.rowcount==0):
        cursor.close()
        raise HTTPException(status_code=404,detail='Invalid Id')
    cursor.close()
    raise HTTPException(status_code=200,detail='Record successfully deleted')