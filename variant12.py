from abc import ABC, abstractmethod

class Parcel(ABC):
    def __init__(self, sender: str):
        self.sender = sender

    @abstractmethod
    def cost(self) -> int:
        pass

class Envelope(Parcel):
    def cost(self) -> int:
        return 8_000

class Box(Parcel):
    def cost(self) -> int:
        return 22_000

class Pallet(Parcel):
    def cost(self) -> int:
        return 150_000

class Label(ABC):
    @abstractmethod
    def stamp(self, parcels: list[Parcel]):
        pass

class PaperLabel(Label):
    def stamp(self, parcels: list[Parcel]):
        for p in parcels:
            print(f"LABEL [{p.sender}] cost: {p.cost()}")

class Warehouse(ABC):
    @abstractmethod
    def notify(self, parcels: list[Parcel]):
        pass

class RadioWarehouse(Warehouse):
    def notify(self, parcels: list[Parcel]):
        for p in parcels:
            print(f"[WH -> {p.sender}] Parcel ready, charge {p.cost()} so'm")

class ShippingService:
    def __init__(self):
        self.parcels: list[Parcel] = []

    def add(self, parcel: Parcel):
        self.parcels.append(parcel)

    def run(self, label: Label, warehouse: Warehouse):
        label.stamp(self.parcels)
        warehouse.notify(self.parcels)

post = ShippingService()
post.add(Envelope("Cypher"))
post.add(Box("Oracle"))
post.add(Pallet("Smith"))

post.run(PaperLabel(), RadioWarehouse())