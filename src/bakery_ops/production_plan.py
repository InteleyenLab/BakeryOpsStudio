from dataclasses import dataclass

@dataclass(frozen=True)
class RecipeBatch:
    name: str
    units: int
    ingredient_cost: float
    labor_cost: float
    packaging_cost: float
    margin: float = 0.35

    def unit_price(self) -> float:
        if self.units <= 0:
            raise ValueError("units must be positive")
        cost = (self.ingredient_cost + self.labor_cost + self.packaging_cost) / self.units
        return round(cost / (1 - self.margin), 2)

    def production_summary(self) -> dict[str, float]:
        price = self.unit_price()
        return {"batch_cost": self.ingredient_cost + self.labor_cost + self.packaging_cost, "unit_price": price, "batch_revenue": round(price * self.units, 2)}