class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleet_threshold = 0
        fleet = 0
        cars = sorted([(p, ((target - p) / s)) for p,s in zip(position,speed)], reverse=True)
        for p, t in cars :
            if t > fleet_threshold :
                fleet += 1
                fleet_threshold = t
        return fleet