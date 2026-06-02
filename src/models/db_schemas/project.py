from pydantic import BaseModel,Field, validator
from typing import Optional
from bson.objectid import ObjectId 
 
class project(BaseModel):
    _id: Optional[ObjectId]
    project_id:str =Field(...,min_length=1)


    @validator('project_id')
    def validate_project_is(cls,value):
        if not value.isalnum():
            raise ValueError('project_id must be alphanumeric')
        
        return value
    
    class config:
        abitrary_types_allowed = True 


        