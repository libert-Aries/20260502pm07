from enum import Enum
from constants import ElementType

class SkillType(Enum):
    NORMAL = "normal"
    EXCLUSIVE = "exclusive"
    HEAL = "heal"
    BUFF = "buff"

class Skill:
    def __init__(self, name: str, skill_type: SkillType, power: int = 0, element: ElementType = None, 
                 description: str = "", heal_amount: int = 0, buff_stat: str = None, 
                 buff_value: float = 0.0, buff_duration: int = 0):
        self.name = name
        self.skill_type = skill_type
        self.power = power
        self.element = element
        self.description = description
        self.heal_amount = heal_amount
        self.buff_stat = buff_stat
        self.buff_value = buff_value
        self.buff_duration = buff_duration
    
    def __str__(self) -> str:
        return f"{self.name} - {self.description}"

SKILLS = {
    "normal_attack": Skill(
        name="普通攻击",
        skill_type=SkillType.NORMAL,
        power=40,
        description="基础物理攻击"
    ),
    "fire_ball": Skill(
        name="火焰球",
        skill_type=SkillType.EXCLUSIVE,
        power=70,
        element=ElementType.FIRE,
        description="发射火焰球攻击敌人"
    ),
    "water_cannon": Skill(
        name="水炮",
        skill_type=SkillType.EXCLUSIVE,
        power=70,
        element=ElementType.WATER,
        description="发射高压水柱攻击敌人"
    ),
    "vine_whip": Skill(
        name="藤鞭",
        skill_type=SkillType.EXCLUSIVE,
        power=70,
        element=ElementType.GRASS,
        description="用藤蔓抽打敌人"
    ),
    "heal": Skill(
        name="自我恢复",
        skill_type=SkillType.HEAL,
        heal_amount=50,
        description="恢复自身50点血量"
    ),
    "swords_dance": Skill(
        name="剑舞",
        skill_type=SkillType.BUFF,
        buff_stat="attack",
        buff_value=0.3,
        buff_duration=5,
        description="攻击提升30%，持续5回合"
    ),
    "defense_curl": Skill(
        name="防御卷曲",
        skill_type=SkillType.BUFF,
        buff_stat="defense",
        buff_value=0.3,
        buff_duration=5,
        description="防御提升30%，持续5回合"
    )
}

def get_element_skill(element: ElementType) -> Skill:
    if element == ElementType.FIRE:
        return SKILLS["fire_ball"]
    elif element == ElementType.WATER:
        return SKILLS["water_cannon"]
    elif element == ElementType.GRASS:
        return SKILLS["vine_whip"]
    return SKILLS["normal_attack"]
