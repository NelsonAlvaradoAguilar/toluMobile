from pydantic import BaseModel


class AdminStats(BaseModel):
    total_rides: int
    active_drivers: int
    total_revenue_estimate: float
    monthly_rides: int
