from __future__ import annotations
from typing import Dict, List, Optional
from constants import ElementType, ELEMENT_ADVANTAGE, EFFECTIVENESS, ELEMENT_NAMES
from skill import Skill, SKILLS, get_element_skill, SkillType

class Pet:
    def __init__(self, name: str, element: ElementType, base_hp: int, base_attack: int, 
                 base_defense: int, base_speed: int, level: int = 1, 
                 current_hp: Optional[int] = None, exp: int = 0, skills: Optional[List[Skill]] = None,
                 buffs: Optional[Dict[str, Dict]] = None):
        self.name = name
        self.element = element
        self.base_hp = base_hp
        self.base_attack = base_attack
        self.base_defense = base_defense
        self.base_speed = base_speed
        self.level = level
        self.max_hp = self._calculate_stat(base_hp)
        self.current_hp = current_hp if current_hp is not None else self.max_hp
        self.exp = exp
        self.exp_to_next_level = self._calculate_exp_needed()
        self.skills = skills if skills is not None else self._get_default_skills()
        self.buffs = buffs if buffs is not None else {}
    
    def _calculate_stat(self, base_stat: int) -> int:
        return int(base_stat + (self.level - 1) * 2)
    
    def _calculate_exp_needed(self) -> int:
        return self.level * 50
    
    def _get_default_skills(self) -> List[Skill]:
        skills = [
            SKILLS["normal_attack"],
            get_element_skill(self.element),
            SKILLS["heal"]
        ]
        if self.level >= 5:
            skills.append(SKILLS["swords_dance"])
        if self.level >= 10:
            skills.append(SKILLS["defense_curl"])
        return skills
    
    @property
    def attack(self) -> int:
        base_attack = self._calculate_stat(self.base_attack)
        if "attack" in self.buffs:
            base_attack = int(base_attack * (1 + self.buffs["attack"]["value"]))
        return base_attack
    
    @property
    def defense(self) -> int:
        base_defense = self._calculate_stat(self.base_defense)
        if "defense" in self.buffs:
            base_defense = int(base_defense * (1 + self.buffs["defense"]["value"]))
        return base_defense
    
    @property
    def speed(self) -> int:
        return self._calculate_stat(self.base_speed)
    
    def is_alive(self) -> bool:
        return self.current_hp > 0
    
    def get_type_effectiveness(self, attacker_element: ElementType) -> float:
        if attacker_element is None:
            return EFFECTIVENESS["effective"]
        
        if ELEMENT_ADVANTAGE.get(attacker_element) == self.element:
            return EFFECTIVENESS["very_effective"]
        elif ELEMENT_ADVANTAGE.get(self.element) == attacker_element:
            return EFFECTIVENESS["not_very_effective"]
        return EFFECTIVENESS["effective"]
    
    def take_damage(self, damage: int) -> int:
        actual_damage = max(1, damage - self.defense // 4)
        self.current_hp = max(0, self.current_hp - actual_damage)
        return actual_damage
    
    def heal(self, amount: int) -> int:
        healed = min(amount, self.max_hp - self.current_hp)
        self.current_hp += healed
        return healed
    
    def add_buff(self, stat: str, value: float, duration: int):
        self.buffs[stat] = {
            "value": value,
            "duration": duration
        }
    
    def update_buffs(self):
        stats_to_remove = []
        for stat, buff_data in self.buffs.items():
            buff_data["duration"] -= 1
            if buff_data["duration"] <= 0:
                stats_to_remove.append(stat)
        
        for stat in stats_to_remove:
            del self.buffs[stat]
    
    def add_exp(self, amount: int) -> bool:
        self.exp += amount
        leveled_up = False
        
        while self.exp >= self.exp_to_next_level:
            self.exp -= self.exp_to_next_level
            self.level += 1
            self.exp_to_next_level = self._calculate_exp_needed()
            self.max_hp = self._calculate_stat(self.base_hp)
            self.current_hp = self.max_hp
            self.skills = self._get_default_skills()
            leveled_up = True
        
        return leveled_up
    
    def __str__(self) -> str:
        return (f"【{self.name}】 Lv.{self.level} ({ELEMENT_NAMES[self.element]}属性)\n"
                f"HP: {self.current_hp}/{self.max_hp}\n"
                f"攻击: {self.attack} | 防御: {self.defense} | 速度: {self.speed}\n"
                f"经验: {self.exp}/{self.exp_to_next_level}")
    
    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "element": self.element.value,
            "base_hp": self.base_hp,
            "base_attack": self.base_attack,
            "base_defense": self.base_defense,
            "base_speed": self.base_speed,
            "level": self.level,
            "current_hp": self.current_hp,
            "exp": self.exp,
            "buffs": self.buffs
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> Pet:
        return cls(
            name=data["name"],
            element=ElementType(data["element"]),
            base_hp=data["base_hp"],
            base_attack=data["base_attack"],
            base_defense=data["base_defense"],
            base_speed=data["base_speed"],
            level=data["level"],
            current_hp=data["current_hp"],
            exp=data["exp"],
            buffs=data.get("buffs", {})
        )
