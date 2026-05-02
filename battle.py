import random
from typing import Tuple, Optional
from pet import Pet
from skill import SkillType
from item import Item, Inventory
from constants import ELEMENT_NAMES, ITEM_TEMPLATES

class Battle:
    def __init__(self, player_pet: Pet, wild_pet: Pet, inventory: Inventory):
        self.player_pet = player_pet
        self.wild_pet = wild_pet
        self.inventory = inventory
        self.turn = 0
        self.is_over = False
        self.winner: Optional[str] = None
    
    def start_battle(self):
        print("\n" + "=" * 50)
        print("野生宠物出现了！")
        print("=" * 50)
        print(f"\n对手: {self.wild_pet.name}")
        print(f"你的宠物: {self.player_pet.name}")
        print("\n战斗开始！")
    
    def display_status(self):
        print("\n" + "-" * 40)
        print(f"{self.player_pet.name} - HP: {self.player_pet.current_hp}/{self.player_pet.max_hp}")
        if self.player_pet.buffs:
            buff_str = ", ".join([f"{k}: +{int(v['value']*100)}% ({v['duration']}回合)" for k, v in self.player_pet.buffs.items()])
            print(f"  Buff: {buff_str}")
        
        print(f"\n{self.wild_pet.name} - HP: {self.wild_pet.current_hp}/{self.wild_pet.max_hp}")
        if self.wild_pet.buffs:
            buff_str = ", ".join([f"{k}: +{int(v['value']*100)}% ({v['duration']}回合)" for k, v in self.wild_pet.buffs.items()])
            print(f"  Buff: {buff_str}")
        print("-" * 40)
    
    def get_player_action(self) -> Tuple[str, Optional[object]]:
        while True:
            print("\n选择你的行动:")
            print("1. 使用技能")
            print("2. 使用道具")
            print("3. 逃跑")
            
            choice = input("请输入选项 (1-3): ").strip()
            
            if choice == "1":
                return self._choose_skill()
            elif choice == "2":
                return self._choose_item()
            elif choice == "3":
                return ("flee", None)
            else:
                print("无效的选项，请重新选择。")
    
    def _choose_skill(self) -> Tuple[str, object]:
        print("\n选择技能:")
        for i, skill in enumerate(self.player_pet.skills, 1):
            print(f"{i}. {skill}")
        print(f"{len(self.player_pet.skills) + 1}. 返回上一级")
        
        while True:
            choice = input("请选择技能: ").strip()
            try:
                idx = int(choice) - 1
                if 0 <= idx < len(self.player_pet.skills):
                    return ("skill", self.player_pet.skills[idx])
                elif idx == len(self.player_pet.skills):
                    return self.get_player_action()
                else:
                    print("无效的选择，请重新输入。")
            except ValueError:
                print("请输入有效的数字。")
    
    def _choose_item(self) -> Tuple[str, object]:
        items = self.inventory.get_all_items()
        
        if not items:
            print("\n背包是空的！")
            return self.get_player_action()
        
        print("\n选择道具:")
        for i, (item, count) in enumerate(items, 1):
            print(f"{i}. {item} x{count}")
        print(f"{len(items) + 1}. 返回上一级")
        
        while True:
            choice = input("请选择道具: ").strip()
            try:
                idx = int(choice) - 1
                if 0 <= idx < len(items):
                    return ("item", items[idx][0])
                elif idx == len(items):
                    return self.get_player_action()
                else:
                    print("无效的选择，请重新输入。")
            except ValueError:
                print("请输入有效的数字。")
    
    def get_wild_action(self) -> Tuple[str, object]:
        hp_percentage = self.wild_pet.current_hp / self.wild_pet.max_hp
        
        if hp_percentage < 0.3 and random.random() < 0.6:
            heal_skill = next((s for s in self.wild_pet.skills if s.skill_type == SkillType.HEAL), None)
            if heal_skill:
                return ("skill", heal_skill)
        
        attack_skills = [s for s in self.wild_pet.skills if s.skill_type in (SkillType.NORMAL, SkillType.EXCLUSIVE)]
        if attack_skills:
            return ("skill", random.choice(attack_skills))
        
        return ("skill", self.wild_pet.skills[0])
    
    def execute_skill(self, attacker: Pet, defender: Pet, skill) -> str:
        result = []
        
        if skill.skill_type in (SkillType.NORMAL, SkillType.EXCLUSIVE):
            effectiveness = defender.get_type_effectiveness(skill.element)
            base_damage = int((skill.power * attacker.attack / 100) * effectiveness)
            actual_damage = defender.take_damage(base_damage)
            
            effectiveness_str = ""
            if effectiveness > 1:
                effectiveness_str = "\n【★★★ 效果拔群！★★★】 伤害 x2！"
            elif effectiveness < 1:
                effectiveness_str = "\n【☆☆☆ 效果不佳... ☆☆☆】 伤害 x0.5！"
            
            result.append(f"{attacker.name}使用了{skill.name}！")
            result.append(f"对{defender.name}造成了{actual_damage}点伤害！{effectiveness_str}")
        
        elif skill.skill_type == SkillType.HEAL:
            healed = attacker.heal(skill.heal_amount)
            result.append(f"{attacker.name}使用了{skill.name}！")
            result.append(f"恢复了{healed}点血量！")
        
        elif skill.skill_type == SkillType.BUFF:
            attacker.add_buff(skill.buff_stat, skill.buff_value, skill.buff_duration)
            stat_name = "攻击" if skill.buff_stat == "attack" else "防御"
            result.append(f"{attacker.name}使用了{skill.name}！")
            result.append(f"{stat_name}提升了{int(skill.buff_value * 100)}%！")
        
        return "\n".join(result)
    
    def execute_item(self, item: Item) -> bool:
        if self.inventory.get_item_count(item.id) <= 0:
            print("没有这个道具了！")
            return False
        
        self.inventory.remove_item(item.id)
        
        if item.type == "heal":
            healed = self.player_pet.heal(item.value)
            print(f"使用了{item.name}，恢复了{healed}点血量！")
        
        elif item.type == "buff":
            self.player_pet.add_buff(item.stat, item.value, item.duration)
            stat_name = "攻击" if item.stat == "attack" else "防御"
            print(f"使用了{item.name}，{stat_name}提升了{int(item.value * 100)}%！")
        
        return True
    
    def check_battle_end(self) -> bool:
        if not self.player_pet.is_alive():
            self.is_over = True
            self.winner = "wild"
            print(f"\n{self.player_pet.name}倒下了...")
            self.player_pet.buffs.clear()
            self.wild_pet.buffs.clear()
            return True
        
        if not self.wild_pet.is_alive():
            self.is_over = True
            self.winner = "player"
            exp_gained = self.wild_pet.level * 20
            print(f"\n{self.wild_pet.name}倒下了！")
            print(f"获得了{exp_gained}点经验值！")
            
            if self.player_pet.add_exp(exp_gained):
                print(f"\n{self.player_pet.name}升级了！")
                print(f"当前等级: Lv.{self.player_pet.level}")
            
            self.player_pet.buffs.clear()
            self.wild_pet.buffs.clear()
            return True
        
        return False
    
    def run(self) -> bool:
        self.start_battle()
        
        while not self.is_over:
            self.turn += 1
            self.display_status()
            
            if self.player_pet.speed >= self.wild_pet.speed:
                player_first = True
            else:
                player_first = False
            
            if player_first:
                action_type, action_obj = self.get_player_action()
                
                if action_type == "flee":
                    if random.random() < 0.5:
                        print("\n成功逃跑了！")
                        return False
                    else:
                        print("\n逃跑失败！")
                elif action_type == "item":
                    self.execute_item(action_obj)
                
                elif action_type == "skill":
                    print()
                    print(self.execute_skill(self.player_pet, self.wild_pet, action_obj))
                
                if self.check_battle_end():
                    break
                
                wild_action_type, wild_action_obj = self.get_wild_action()
                print()
                print(self.execute_skill(self.wild_pet, self.player_pet, wild_action_obj))
                
                if self.check_battle_end():
                    break
            else:
                wild_action_type, wild_action_obj = self.get_wild_action()
                print()
                print(self.execute_skill(self.wild_pet, self.player_pet, wild_action_obj))
                
                if self.check_battle_end():
                    break
                
                action_type, action_obj = self.get_player_action()
                
                if action_type == "flee":
                    if random.random() < 0.5:
                        print("\n成功逃跑了！")
                        return False
                    else:
                        print("\n逃跑失败！")
                elif action_type == "item":
                    self.execute_item(action_obj)
                
                elif action_type == "skill":
                    print()
                    print(self.execute_skill(self.player_pet, self.wild_pet, action_obj))
                
                if self.check_battle_end():
                    break
            
            self.player_pet.update_buffs()
            self.wild_pet.update_buffs()
        
        return self.winner == "player"
