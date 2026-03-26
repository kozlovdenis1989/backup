from pydantic import BaseModel, StrictInt, StrictStr, Field

class Post(BaseModel):
    userId: StrictInt = Field(ge=1, le=10) 
    id: StrictInt = Field(ge=1)
    title: StrictStr = Field(min_length=5)
    body: StrictStr