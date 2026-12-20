class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleet_threshold = 0
        fleet = 0
        cars = sorted(zip(position, speed), reverse=True)
        for p, s in cars :
            t = (target - p) / s
            if t > fleet_threshold :
                fleet += 1
                fleet_threshold = t
        return fleet