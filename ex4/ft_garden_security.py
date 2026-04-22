#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, age_old: int) -> None:
        if self.security(height, age_old, name) == 1:
            return
        self._name = name.capitalize()
        self._height = height
        self._age_old = age_old

    def security(height: float, age: int, name: str) -> int:
        if height< 0 or age < 0:
            print(f"{name.capitalize()}: Error. Invalid values")
            return 1
        else:
            return 0

    def set_height(self, new_height: int) -> None:
        if new_height < 0:
            print(f"{self._name}: Error. Invalid values")
            return
        
    def get_height(self) -> int:
        height = self._height
        return height
    
    def set_age(self):

    def get_age(self) -> float:
        age = self._age_old
        return age
    
    def show(self) -> None:
        print(f"{self._name}: {self._height:.1f}cm, {self._age_old} days old")

    def grow(self, growth: float, days: int) -> None:
        print("=== Garden Plant Growth ===")
        print(f"{self._name}: {self._height:.1f}cm, {self._age_old} days old")
        for i in range(1, days+1):
            print(f"=== Day {i} ===")
            self._height += growth
            Plant.age(self, self._age_old, 1)
            round(self._height, 1)
            print(f"{self._name}: {self._height:.1f}cm, {self._age_old} days old")

    def age(self, age: int, cicle: int) -> None:
        age += cicle
        self._age_old = age