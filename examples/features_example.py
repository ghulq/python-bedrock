"""Example demonstrating protocol features."""
import asyncio
from python_bedrock.protocol.types import Vector2f, Vector3f
from python_bedrock.protocol.nbt import NBTCompound, NBTString, NBTInt, NBTList, TagType
from python_bedrock.protocol.entities import EntityManager, Player, ItemEntity, EntityType
from python_bedrock.protocol.inventory import WindowManager, PlayerInventory, ItemStack, WindowType

async def main():
    """Run feature demonstration."""
    # Create managers
    entity_manager = EntityManager()
    window_manager = WindowManager()
    
    # Create a player
    player = Player(
        entity_id=entity_manager.get_next_entity_id(),
        position=Vector3f(0, 64, 0),
        rotation=Vector2f(0, 0),
        username="TestPlayer",
        skin_data={}
    )
    
    # Add player to world
    entity_manager.add_entity(player)
    print(f"Added player {player.username} with ID {player.entity_id}")
    
    # Create player inventory
    inventory = PlayerInventory(window_manager.next_window_id)
    window_manager.windows[inventory.window_id] = inventory
    print(f"Created inventory with ID {inventory.window_id}")
    
    # Add some items to inventory
    diamond_sword = ItemStack(
        item_id=276,  # Diamond Sword
        count=1,
        metadata=0,
        nbt=NBTCompound("", {
            "display": NBTCompound("display", {
                "Name": NBTString("Name", "§bMighty Sword"),
                "Lore": NBTList("Lore", TagType.STRING, [
                    NBTString("", "A powerful sword"),
                    NBTString("", "§dVery rare")
                ])
            }),
            "Enchantments": NBTList("Enchantments", TagType.COMPOUND, [
                NBTCompound("", {
                    "id": NBTString("id", "sharpness"),
                    "lvl": NBTInt("lvl", 5)
                })
            ])
        })
    )
    
    inventory.set_slot(0, diamond_sword)
    print("Added diamond sword to hotbar slot 0")
    
    # Add some blocks
    stone_stack = ItemStack(item_id=1, count=64)  # Stone
    dirt_stack = ItemStack(item_id=3, count=64)   # Dirt
    
    inventory.set_slot(1, stone_stack)
    inventory.set_slot(2, dirt_stack)
    print("Added stone and dirt stacks to hotbar")
    
    # Create a chest
    chest = window_manager.create_window(
        window_type=WindowType.CONTAINER,
        size=27,
        title="Large Chest"
    )
    print(f"Created chest with ID {chest.window_id}")
    
    # Add items to chest
    chest.add_item(ItemStack(item_id=264, count=5))  # Diamonds
    chest.add_item(ItemStack(item_id=266, count=32)) # Gold Ingots
    print("Added items to chest")
    
    # Spawn some items in the world
    diamond = ItemEntity(
        entity_id=entity_manager.get_next_entity_id(),
        position=Vector3f(5, 64, 0),
        rotation=Vector2f(0, 0),
        item_data={
            "item_id": 264,
            "count": 1
        }
    )
    entity_manager.add_entity(diamond)
    print(f"Spawned diamond entity at {diamond.position}")
    
    # Find nearby entities
    nearby = entity_manager.get_entities_in_range(
        position=player.position,
        radius=10
    )
    print("\nNearby entities:")
    for entity in nearby:
        if isinstance(entity, Player):
            print(f"- Player {entity.username} at {entity.position}")
        elif isinstance(entity, ItemEntity):
            print(f"- Item entity {entity.item_data} at {entity.position}")
    
    # Demonstrate inventory operations
    print("\nInventory operations:")
    
    # Count stones
    stone_count = inventory.count_item(1)
    print(f"Stone count: {stone_count}")
    
    # Remove some stones
    removed = inventory.remove_item(1, 32)
    print(f"Removed {removed} stones")
    
    # Try to add too many items
    overflow = inventory.add_item(ItemStack(item_id=1, count=128))
    print(f"Tried to add 128 stones, {overflow} couldn't fit")
    
    # Clean up
    window_manager.remove_window(chest.window_id)
    entity_manager.remove_entity(diamond.entity_id)
    entity_manager.remove_entity(player.entity_id)
    print("\nCleaned up entities and windows")

if __name__ == "__main__":
    asyncio.run(main())