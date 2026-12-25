
class DrivingStrategy:
    def get_eta(self, miles):
        return f"Driving: ~{miles * 2} mins"


class WalkingStrategy:
    def get_eta(self, miles):
        return f"Walking: ~{miles * 20} mins"


class Navigator:
    def __init__(self, strategy):
        self.strategy = strategy

    def plan_trip(self, miles):
        return self.strategy.get_eta(miles)


gps = Navigator(DrivingStrategy())
print(gps.plan_trip(5))  # Driving: ~10 mins

# Swap strategy at runtime without modifying Navigator
gps.strategy = WalkingStrategy()
print(gps.plan_trip(5))  # Walking: ~100 mins