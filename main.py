import random
import sys
from constants import PET_TEMPLATES, WILD_PET_TEMPLATES, ITEM_TEMPLATES, ELEMENT_NAMES
from pet import Pet
from item import Inventory, Item
from battle import Battle
from save_manager import SaveManager

class Game:
    def __init__(self):
        self.player_pet: Pet = None
        self.inventory: Inventory = None
        self.gold: int = 500
        self.running: bool = True
    
    def display_title(self):
        print("\n" + "=" * 60)
        print("                    宠物对战冒险")
        print("=" * 60)
        print("  欢迎来到宠物对战世界！")
        print()
    
    def display_main_menu(self):
        print("\n" + "-" * 60)
        print("主菜单")
        print("-" * 60)
        print("1. 开始新游戏")
        if SaveManager.has_save():
            print("2. 继续游戏")
        print("0. 退出游戏")
        print("-" * 60)
    
    def choose_starter_pet(self) -> Pet:
        print("\n" + "-" * 60)
        print("选择你的初始宠物:")
        print("-" * 60)
        
        for i, template in enumerate(PET_TEMPLATES, 1):
            print(f"\n{i}. {template['name']} ({ELEMENT_NAMES[template['element']]}属性)")
            print(f"   基础HP: {template['base_hp']}")
            print(f"   攻击: {template['base_attack']} | 防御: {template['base_defense']} | 速度: {template['base_speed']}")
        
        while True:
            choice = input("\n请选择 (1-3): ").strip()
            try:
                idx = int(choice) - 1
                if 0 <= idx < len(PET_TEMPLATES):
                    template = PET_TEMPLATES[idx]
                    pet = Pet(
                        name=template["name"],
                        element=template["element"],
                        base_hp=template["base_hp"],
                        base_attack=template["base_attack"],
                        base_defense=template["base_defense"],
                        base_speed=template["base_speed"]
                    )
                    print(f"\n你选择了{pet.name}！")
                    return pet
                else:
                    print("无效的选择，请重新输入。")
            except ValueError:
                print("请输入有效的数字。")
    
    def start_new_game(self):
        print("\n开始新游戏...")
        self.player_pet = self.choose_starter_pet()
        self.inventory = Inventory()
        
        potion_template = next((t for t in ITEM_TEMPLATES if t["id"] == "potion"), None)
        if potion_template:
            self.inventory.add_item(Item.from_template(potion_template), 3)
        
        self.gold = 500
        print("\n获得了3个回血药水和500金币作为初始物品！")
        input("按Enter键继续...")
    
    def load_game(self):
        print("\n加载存档中...")
        save_data = SaveManager.load_game()
        if save_data:
            self.player_pet = save_data["player_pet"]
            self.inventory = save_data["inventory"]
            self.gold = save_data["gold"]
            print("存档加载成功！")
            print(f"\n你的宠物: {self.player_pet.name} Lv.{self.player_pet.level}")
            return True
        else:
            print("加载存档失败。")
            return False
    
    def display_game_menu(self):
        print("\n" + "-" * 60)
        print("游戏菜单")
        print("-" * 60)
        print(f"当前宠物: {self.player_pet.name} Lv.{self.player_pet.level}")
        print(f"HP: {self.player_pet.current_hp}/{self.player_pet.max_hp}")
        print(f"金币: {self.gold}")
        print("-" * 60)
        print("1. 外出冒险（遭遇野生宠物）")
        print("2. 查看宠物状态")
        print("3. 查看背包")
        print("4. 商店")
        print("5. 休息恢复")
        print("6. 保存游戏")
        print("0. 返回主菜单")
        print("-" * 60)
    
    def encounter_wild_pet(self):
        if not self.player_pet.is_alive():
            print("\n你的宠物已经倒下了，需要先休息恢复！")
            return
        
        print("\n你来到了野外...")
        if random.random() < 0.8:
            template = random.choice(WILD_PET_TEMPLATES)
            level_modifier = random.randint(-2, 2)
            wild_level = max(1, self.player_pet.level + level_modifier)
            
            wild_pet = Pet(
                name=template["name"],
                element=template["element"],
                base_hp=template["base_hp"],
                base_attack=template["base_attack"],
                base_defense=template["base_defense"],
                base_speed=template["base_speed"],
                level=wild_level
            )
            
            print(f"\n遭遇了野生的{wild_pet.name}！")
            print(f"等级: Lv.{wild_level}")
            
            battle = Battle(self.player_pet, wild_pet, self.inventory)
            battle.run()
            
            if not self.player_pet.is_alive():
                print("\n战斗失败了...你被送回了城镇。")
                self.player_pet.current_hp = self.player_pet.max_hp // 2
        else:
            print("\n今天运气不太好，没有遇到野生宠物...")
        
        input("\n按Enter键继续...")
    
    def view_pet_status(self):
        print("\n" + "=" * 60)
        print("宠物状态")
        print("=" * 60)
        print(self.player_pet)
        print("\n技能列表:")
        for i, skill in enumerate(self.player_pet.skills, 1):
            print(f"  {i}. {skill}")
        print("=" * 60)
        input("\n按Enter键继续...")
    
    def view_inventory(self):
        print("\n" + "=" * 60)
        print("背包")
        print("=" * 60)
        
        items = self.inventory.get_all_items()
        if not items:
            print("背包是空的。")
        else:
            for item, count in items:
                print(f"  - {item.name} x{count}")
                print(f"    {item.description}")
        
        print(f"\n金币: {self.gold}")
        print("=" * 60)
        input("\n按Enter键继续...")
    
    def shop(self):
        print("\n" + "=" * 60)
        print("商店")
        print("=" * 60)
        print(f"当前金币: {self.gold}")
        print("\n商品列表:")
        
        for i, template in enumerate(ITEM_TEMPLATES, 1):
            print(f"\n{i}. {template['name']}")
            print(f"   {template['description']}")
            print(f"   价格: {template['price']}金币")
        
        print(f"\n{len(ITEM_TEMPLATES) + 1}. 离开商店")
        
        while True:
            choice = input("\n请选择要购买的物品: ").strip()
            try:
                idx = int(choice) - 1
                if 0 <= idx < len(ITEM_TEMPLATES):
                    template = ITEM_TEMPLATES[idx]
                    if self.gold >= template["price"]:
                        self.gold -= template["price"]
                        self.inventory.add_item(Item.from_template(template))
                        print(f"\n购买了{template['name']}！")
                        print(f"剩余金币: {self.gold}")
                    else:
                        print("\n金币不足！")
                elif idx == len(ITEM_TEMPLATES):
                    break
                else:
                    print("无效的选择，请重新输入。")
            except ValueError:
                print("请输入有效的数字。")
        
        input("\n按Enter键继续...")
    
    def rest(self):
        print("\n" + "=" * 60)
        print("宠物中心")
        print("=" * 60)
        
        if self.player_pet.current_hp == self.player_pet.max_hp:
            print("\n你的宠物状态很好，不需要休息。")
        else:
            cost = 50
            if self.gold >= cost:
                print(f"\n休息恢复需要{cost}金币。")
                confirm = input("是否要休息恢复？(y/n): ").strip().lower()
                if confirm == 'y':
                    self.gold -= cost
                    self.player_pet.current_hp = self.player_pet.max_hp
                    self.player_pet.buffs.clear()
                    print(f"\n{self.player_pet.name}已经完全恢复了！")
                    print(f"剩余金币: {self.gold}")
            else:
                print(f"\n金币不足！需要{cost}金币，当前只有{self.gold}金币。")
        
        input("\n按Enter键继续...")
    
    def save_game(self):
        SaveManager.save_game(self.player_pet, self.inventory, self.gold)
        input("\n按Enter键继续...")
    
    def game_loop(self):
        while self.running:
            self.display_game_menu()
            choice = input("请选择 (0-6): ").strip()
            
            if choice == "1":
                self.encounter_wild_pet()
            elif choice == "2":
                self.view_pet_status()
            elif choice == "3":
                self.view_inventory()
            elif choice == "4":
                self.shop()
            elif choice == "5":
                self.rest()
            elif choice == "6":
                self.save_game()
            elif choice == "0":
                print("\n返回主菜单...")
                confirm = input("是否要保存游戏？(y/n): ").strip().lower()
                if confirm == 'y':
                    self.save_game()
                break
            else:
                print("\n无效的选项，请重新选择。")
    
    def main_menu(self):
        while self.running:
            self.display_title()
            self.display_main_menu()
            
            choice = input("请选择: ").strip()
            
            if choice == "1":
                self.start_new_game()
                self.game_loop()
            elif choice == "2" and SaveManager.has_save():
                if self.load_game():
                    self.game_loop()
            elif choice == "0":
                print("\n感谢游玩！再见！")
                self.running = False
            else:
                print("\n无效的选项，请重新选择。")
    
    def run(self):
        try:
            self.main_menu()
        except KeyboardInterrupt:
            print("\n\n游戏已中断。")
            if self.player_pet and SaveManager.has_save():
                confirm = input("\n是否要保存游戏？(y/n): ").strip().lower()
                if confirm == 'y':
                    self.save_game()

if __name__ == "__main__":
    game = Game()
    game.run()
