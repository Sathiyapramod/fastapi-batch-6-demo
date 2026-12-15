from pydantic import BaseModel, Field

"""
company_name -> Required,string and should not have more than 15 characters
branches -> Required,int and minimum 3 and maximum 50 
contact_name -> Optional,string and minimum 8 characters and maximum 20 characters

"""


class CompanySchema(BaseModel):
    company_name: str = Field(..., max_length=15)
    branches: int = Field(..., lt=50, gt=3)
    contact_name: str = Field(min_length=8, max_length=20)
