import logging
from typing import List
from .src.base import Vehicle
from .src.factories import USVehicleFactory, EUVehicleFactory

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


def run_factory_demo():
    us_factory = USVehicleFactory()
    eu_factory = EUVehicleFactory()

    vehicles: List[Vehicle] = [
        us_factory.create_car("Ford", "Mustang"),
        eu_factory.create_car("Volkswagen", "Golf"),
        us_factory.create_motorcycle("Harley-Davidson", "Sportster"),
        eu_factory.create_motorcycle("BMW", "R1250GS"),
    ]

    for vehicle in vehicles:
        vehicle.start_engine()


if __name__ == "__main__":
    run_factory_demo()
