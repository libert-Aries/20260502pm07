from typing import Dict, List, Optional
from constants import ITEM_TEMPLATES

class Item:
    def __init__(self, item_id: str, name: str, description: str, item_type: str, 
                 value: int, price: int, stat: Optional[str] = None, duration: Optional[int] = None):
        self.id = item_id
        self.name = name
        self.description = description
        self.type = item_type
        self.value = value
        self.price = price
        self.stat = stat
        self.duration = duration
    
    def __str__(self) -> str:
        return f"{self.name} - {self.description}"
    
    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "type": self.type,
            "value": self.value,
            "price": self.price,
            "stat": self.stat,
            "duration": self.duration
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> Item:
        return cls(
            item_id=data["id"],
            name=data["name"],
            description=data["description"],
            item_type=data["type"],
            value=data["value"],
            price=data["price"],
            stat=data.get("stat"),
            duration=data.get("duration")
        )
    
    @classmethod
    def from_template(cls, template: dict) -> Item:
        return cls(
            item_id=template["id"],
            name=template["name"],
            description=template["description"],
            item_type=template["type"],
            value=template["value"],
            price=template["price"],
            stat=template.get("stat"),
            duration=template.get("duration")
        )

class Inventory:
    def __init__(self):
        self.items: Dict[str, int] = {}
    
    def add_item(self, item: Item, quantity: int = 1):
        if item.id in self.items:
            self.items[item.id] += quantity
        else:
            self.items[item.id] = quantity
    
    def remove_item(self, item_id: str, quantity: int = 1) -> bool:
        if item_id not in self.items or self.items[item_id] < quantity:
            return False
        
        self.items[item_id] -= quantity
        if self.items[item_id] <= 0:
            del self.items[item_id]
        return True
    
    def get_item_count(self, item_id: str) -> int:
        return self.items.get(item_id, 0)
    
    def get_all_items(self) -> List[tuple]:
        result = []
        for item_id, count in self.items.items():
            item_template = next((t for t in ITEM_TEMPLATES if t["id"] == item_id), None)
            if item_template:
                result.append((Item.from_template(item_template), count))
        return result
    
    def to_dict(self) -> dict:
        return {"items": self.items}
    
    @classmethod
    def from_dict(cls, data: dict) -> Inventory:
        inventory = cls()
        inventory.items = data.get("items", {})
        return inventory
