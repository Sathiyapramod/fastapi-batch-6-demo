from database import Base
from sqlalchemy import Column, Integer, String


class Students(Base):
    # defining my table name below
    __tablename__ = "students"

    # create columns & its data types
    id = Column(Integer, primary_key=True, autoincrement=True)
    student_name = Column(String)
    email = Column(String)
    phone = Column(String)


"""
id -> int primary key
student_name
email
phone

"""
