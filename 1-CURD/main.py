
from fastapi import FastAPI,Depends,HTTPException
from schemas import StudentSchema,StudentUpdateSchema
from sqlalchemy.orm import Session
from sqlalchemy import select,update,delete
from database import get_db,engine
from models import Student,Base


app = FastAPI()
Base.metadata.create_all(bind = engine)

#adding students to DataBase
@app.post("/add")
def add_student(student : StudentSchema , db : Session = Depends(get_db) ):
    #convert it into DataBase model
    new_student = Student(
        id = student.id,
        name = student.name,
        branch = student.branch     
    )
    db.add(new_student) 
    db.commit()
    return "student added to DataBase successfully"   

#Retriveing Students from DataBase
@app.get("/get")
def get_students(db : Session = Depends(get_db)):
    statement = select(Student)
    Students = db.execute(
        statement
    ).scalars().all()
    
    return Students

#Updating students

#1.complete update
@app.put("/update/{id}")
def update_student(id : str ,student : StudentUpdateSchema, db : Session = Depends(get_db)):
    statement = update(Student).where(Student.id == id).values(
        name = student.name,
        branch = student.branch
    )
    
    res = db.execute(statement)
    
    if res.rowcount == 0 :
        raise HTTPException(
            status_code = 404,
            detail="Student Not Found"
        )
    db.commit()
    
    return "updated successfully........."


@app.delete("/delete/{id}")
def update_student(id : str , db : Session = Depends(get_db)):
    statement = delete(Student).where(Student.id == id)
    res = db.execute(statement)
    
    if res.rowcount == 0 :
        raise HTTPException(
            status_code = 404,
            detail="Student Not Found"
        )
    db.commit()
    
    return "Deleted successfully........."