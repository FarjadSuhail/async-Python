#from customer_app.validation import validate_email
from customer_app.models import Customer

# def register_customer(name: str, email: str) -> str:
#     if name != "":
#         if validate_email(email): 
#             return "All good!"
#         else:
#             return "Invalid Email"
#     else:
#         return "Invalid Name"


# def register_customer(name: str, email: str) -> str:
#     if not name:
#         return "Invalid Name"
#     if not validate_email(email):
#         return "Invalid Email"
#     return "Registration Successful"


# def get_cutomer_name(customer_id: int) -> str | None:
#     if customer_id == 1:
#         return "John"
#     else:
#         return None


customer = Customer(
    name="John",
    email="aabc@gmail.com",
    age= "18"
)

# print(customer.age)
# print(type(customer.age))



print(customer.model_dump())
print(customer.model_dump_json())

print(type(customer.model_dump()))
print(type(customer.model_dump_json()))



data = {
    "name": "   John   ",
    "email": "john@example.com",
    "age": "30"
}

customer = Customer.model_validate(data)

print(customer.name)
print(customer.age)
print(type(customer.age))