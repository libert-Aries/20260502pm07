import json
import os
from typing import Optional
from constants import SAVE_FILE
from pet import Pet
from item import Inventory

class SaveManager:
    @staticmethod
    def save_game(player_pet: Pet, inventory: Inventory, gold: int) -> bool:
        try:
            save_data = {
                "player_pet": player_pet.to_dict(),
                "inventory": inventory.to_dict(),
                "gold": gold
            }
            
            with open(SAVE_FILE, 'w', encoding='utf-8') as f:
                json.dump(save_data, f, ensure_ascii=False, indent=4)
            
            print("游戏已保存！")
            return True
        except Exception as e:
            print(f"保存失败: {e}")
            return False
    
    @staticmethod
    def load_game() -> Optional[dict]:
        if not os.path.exists(SAVE_FILE):
            return None
        
        try:
            with open(SAVE_FILE, 'r', encoding='utf-8') as f:
                save_data = json.load(f)
            
            player_pet = Pet.from_dict(save_data["player_pet"])
            inventory = Inventory.from_dict(save_data["inventory"])
            gold = save_data.get("gold", 500)
            
            return {
                "player_pet": player_pet,
                "inventory": inventory,
                "gold": gold
            }
        except Exception as e:
            print(f"加载存档失败: {e}")
            return None
    
    @staticmethod
    def has_save() -> bool:
        return os.path.exists(SAVE_FILE)
    
    @staticmethod
    def delete_save() -> bool:
        try:
            if os.path.exists(SAVE_FILE):
                os.remove(SAVE_FILE)
                print("存档已删除。")
            return True
        except Exception as e:
            print(f"删除存档失败: {e}")
            return False
