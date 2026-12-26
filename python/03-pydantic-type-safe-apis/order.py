from pydantic import BaseModel, ConfigDict, Field


class Order(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")

    item: str = Field(min_length=1)
    quantity: int = Field(ge=1, le=100)
    price: int = Field(ge=0)

    def total(self):
        return self.quantity * self.price
