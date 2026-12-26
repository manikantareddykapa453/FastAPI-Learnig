from pydantic import BaseModel,Field
from typing import Literal

class StudentSchema(BaseModel):
    id:str
    name:str = Field(min_length = 3, max_length = 10)
    branch:str = Literal["CSE" , "ECE" , "EEE"]
    
class StudentUpdateSchema(BaseModel):
    name:str = Field(min_length = 3, max_length = 10)
    branch:str = Literal["CSE" , "ECE" , "EEE"]
    