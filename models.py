from pydantic import BaseModel, Field, EmailStr, field_validator, model_validator


class Address(BaseModel):

    city: str = Field(min_length=2)
    state: str = Field(min_length=2)
    pincode: str = Field(pattern=r"^[0-9]{6}$")


class Marks(BaseModel):

    python: float = Field(ge=0, le=100)
    sql: float = Field(ge=0, le=100)
    maths: float = Field(ge=0, le=100)

    @model_validator(mode="after")
    def validate_average(self):

        total = self.python + self.sql + self.maths
        average = total / 3

        if average < 40:
            raise ValueError(
                f"Average marks must be at least 40. Current average: {average:.2f}"
            )

        return self


class Student(BaseModel):

    id: int = Field(gt=0)
    name: str = Field(min_length=3)
    age: int = Field(ge=18, le=60)
    email: EmailStr
    course: str
    phone: str = Field(pattern=r"^[6-9][0-9]{9}$")

    address: Address
    marks: Marks

    @field_validator("name")
    @classmethod
    def validate_name(cls, value):

        if not value.replace(" ", "").isalpha():
            raise ValueError(
                "Name must contain only letters and spaces"
            )

        return value.title()