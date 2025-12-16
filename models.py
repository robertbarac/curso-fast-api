from email.policy import default
from pydantic import BaseModel
from typing import List
from sqlmodel import SQLModel, Field, Relationship

class CustomerPlan(SQLModel, table=True):
    id: int | None = Field(primary_key=True)
    plan_id: int | None = Field(foreign_key="plan.id")
    customer_id: int | None = Field(foreign_key="customer.id")


class Plan(SQLModel, table=True):
    id: int | None = Field(primary_key=True)
    name: str = Field(default=None)
    price: int = Field(default=None)
    description: str = Field(default=None)
    customers: list["Customer"] = Relationship(back_populates="plans", link_model=CustomerPlan)


class CustomerBase(SQLModel):
    name: str = Field(default=None)
    description: str | None = Field(default=None)
    email: str = Field(default=None)
    age: int = Field(default=None)

class CustomerCreate(CustomerBase):
    pass


class Customer(CustomerBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    transactions: list["Transaction"] = Relationship(back_populates="customer")
    plans: list[Plan] = Relationship(back_populates="customers", link_model=CustomerPlan)


class CustomerUpdate(CustomerBase):
    name: str | None = Field(default=None)
    description: str | None = Field(default=None)
    email: str | None = Field(default=None)
    age: int | None = Field(default=None)

class TransactionBase(SQLModel):
    amount: int
    description: str

class Transaction(TransactionBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    customer_id: int | None = Field(foreign_key="customer.id")
    customer: "Customer" = Relationship(back_populates="transactions")

class TransactionCreate(TransactionBase):
    customer_id: int | None = Field(foreign_key="customer.id")
    customer: "Customer" = Relationship(back_populates="transactions")

class TransactionUpdate(TransactionBase):
    customer_id: int | None = Field(default=None)

class Invoice(BaseModel):
    id: int
    customer: CustomerBase
    transactions: list[Transaction]

    def total(self):
        return sum(transaction.amount for transaction in self.transactions)