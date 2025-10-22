"""Example of packet encoding and decoding."""
import asyncio
from python_bedrock.protocol.types import (
    Vector2f, Vector3f, Vector3i, MetadataDictionary, MetadataValue
)
from python_bedrock.protocol.packets import PacketID, Packet, LoginPacket, PlayStatusPacket, StartGamePacket, create_packet

def encode_example():
    """Example of encoding packets."""
    # Create a login packet
    login = LoginPacket(
        protocol_version=475,  # Current protocol version
        tokens={
            "chain": ["token1", "token2"],
            "clientData": "client_data"
        }
    )
    login_data = login.write()
    print(f"Encoded login packet ({len(login_data)} bytes)")
    
    # Create a play status packet
    status = PlayStatusPacket(PlayStatusPacket.Status.LOGIN_SUCCESS)
    status_data = status.write()
    print(f"Encoded status packet ({len(status_data)} bytes)")
    
    # Create a start game packet
    start_game = StartGamePacket(
        entity_id=1,
        runtime_entity_id=1,
        game_mode=1,  # Creative
        spawn_position=Vector3f(0.0, 64.0, 0.0),
        rotation=Vector2f(0.0, 0.0),
        seed=12345,
        dimension=0,  # Overworld
        generator=2,  # Infinite
        game_rules={
            "doTileDrops": True,
            "doMobSpawning": True,
            "keepInventory": False
        },
        difficulty=2,  # Normal
        spawn_position_world=Vector3i(0, 64, 0),
        achieved_using_cheats=False,
        rain_level=0.0,
        lightning_level=0.0,
        has_confirmed_platform_locked_content=False,
        is_multiplayer=True,
        broadcast_to_lan=True,
        xbox_live_broadcast_mode=0,
        platform_broadcast_mode=0,
        enable_commands=True,
        is_texturepacks_required=False,
        game_rules_updated=False,
        experiments=[],
        has_locked_behavior_pack=False,
        has_locked_resource_pack=False,
        is_from_locked_world_template=False,
        is_from_world_template=False,
        is_world_template_option_locked=False,
        spawn_biome_type=0,
        custom_biome_name="",
        education_shared_resource_uri=""
    )
    start_game_data = start_game.write()
    print(f"Encoded start game packet ({len(start_game_data)} bytes)")
    
    return login_data, status_data, start_game_data

def decode_example(login_data: bytes, status_data: bytes, start_game_data: bytes):
    """Example of decoding packets."""
    # Decode login packet
    login = create_packet(PacketID.LOGIN, login_data)
    print("\nDecoded login packet:")
    print(f"Protocol: {login.protocol_version}")
    print(f"Tokens: {login.tokens}")
    
    # Decode status packet
    status = create_packet(PacketID.PLAY_STATUS, status_data)
    print("\nDecoded status packet:")
    print(f"Status: {status.status.name}")
    
    # Decode start game packet
    start_game = create_packet(PacketID.START_GAME, start_game_data)
    print("\nDecoded start game packet:")
    print(f"Entity ID: {start_game.entity_id}")
    print(f"Game mode: {start_game.game_mode}")
    print(f"Spawn position: {start_game.spawn_position}")
    print(f"Game rules: {start_game.game_rules}")

def main():
    """Run encoding/decoding example."""
    print("Encoding packets...")
    login_data, status_data, start_game_data = encode_example()
    
    print("\nDecoding packets...")
    decode_example(login_data, status_data, start_game_data)

if __name__ == "__main__":
    main()