from enum import Enum

class ElementType(Enum):
    FIRE = "fire"
    WATER = "water"
    GRASS = "grass"

ELEMENT_ADVANTAGE = {
    ElementType.FIRE: ElementType.GRASS,
    ElementType.WATER: ElementType.FIRE,
    ElementType.GRASS: ElementType.WATER
}

ELEMENT_NAMES = {
    ElementType.FIRE: "火",
    ElementType.WATER: "水",
    ElementType.GRASS: "草"
}

EFFECTIVENESS = {
    "very_effective": 2.0,
    "effective": 1.0,
    "not_very_effective": 0.5
}

SAVE_FILE = "game_save.json"

PET_TEMPLATES = [
    {
        "name": "小火龙",
        "element": ElementType.FIRE,
        "base_hp": 100,
        "base_attack": 55,
        "base_defense": 40,
        "base_speed": 90
    },
    {
        "name": "杰尼龟",
        "element": ElementType.WATER,
        "base_hp": 110,
        "base_attack": 45,
        "base_defense": 50,
        "base_speed": 70
    },
    {
        "name": "妙蛙种子",
        "element": ElementType.GRASS,
        "base_hp": 105,
        "base_attack": 50,
        "base_defense": 45,
        "base_speed": 80
    }
]

WILD_PET_TEMPLATES = [
    {
        "name": "野生小火龙",
        "element": ElementType.FIRE,
        "base_hp": 80,
        "base_attack": 45,
        "base_defense": 35,
        "base_speed": 80
    },
    {
        "name": "野生杰尼龟",
        "element": ElementType.WATER,
        "base_hp": 90,
        "base_attack": 40,
        "base_defense": 45,
        "base_speed": 60
    },
    {
        "name": "野生妙蛙种子",
        "element": ElementType.GRASS,
        "base_hp": 85,
        "base_attack": 42,
        "base_defense": 38,
        "base_speed": 70
    }
]

ITEM_TEMPLATES = [
    {
        "id": "potion",
        "name": "回血药水",
        "description": "恢复50点血量",
        "type": "heal",
        "value": 50,
        "price": 100
    },
    {
        "id": "super_potion",
        "name": "高级回血药水",
        "description": "恢复100点血量",
        "type": "heal",
        "value": 100,
        "price": 200
    },
    {
        "id": "attack_buff",
        "name": "攻击增强剂",
        "description": "攻击提升20%，持续5回合",
        "type": "buff",
        "stat": "attack",
        "value": 0.2,
        "duration": 5,
        "price": 150
    },
    {
        "id": "defense_buff",
        "name": "防御增强剂",
        "description": "防御提升20%，持续5回合",
        "type": "buff",
        "stat": "defense",
        "value": 0.2,
        "duration": 5,
        "price": 150
    }
]
