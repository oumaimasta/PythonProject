from pydantic import BaseModel, EmailStr, field_validator
class User(BaseModel):
    name: str
    email: EmailStr
    account_id: int

    #validation personnalise
    @field_validator("account_id")
    def validate_account_id(cls, value):
        if value <= 0:
            raise ValueError(f"account_id must be positive: {value}")
        return value

user = User(
    name="oumaima",
    email="oumaimasta19@gmail.com",
    account_id=12345,
)
print(user.name)
print(user.email)
print(user.account_id)

#tester avec un champ invalide
user2 = User(name='oumaima', email='oumaimasta19@gmailcom', account_id='hello')
print(user2)

#validation de email
user3 = User(name='oumaima', email='oumaima', account_id=12345)
print(user3)

#validation personnalise
user4 = User(name='oumaima', email='oumaima', account_id=-12345)
print(user4)

#conversion d'un modele Pydantic en JSON
user_json_str = user.model_dump_json()
print(user_json_str)
#un objet dictionaire python au lieu de chaine JSON
user_json_obj = user.model_dump()

