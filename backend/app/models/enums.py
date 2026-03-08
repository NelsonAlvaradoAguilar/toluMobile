import enum


class UserRole(str, enum.Enum):
    customer = "customer"
    driver = "driver"
    admin = "admin"


class DriverStatus(str, enum.Enum):
    active = "active"
    inactive = "inactive"


class RideStatus(str, enum.Enum):
    pending = "pending"
    accepted = "accepted"
    in_progress = "in_progress"
    completed = "completed"
    cancelled = "cancelled"


class PaymentMethod(str, enum.Enum):
    cash = "cash"


class PaymentStatus(str, enum.Enum):
    pending = "pending"
    paid = "paid"
    failed = "failed"
