"""Test packet serialization and deserialization."""
import pytest
from python_bedrock.datatypes.packets import PacketHeader, Packet, LoginToken, LoginPacket, PlayStatusPacket, DisconnectPacket, TextPacket, NetworkSettingsPacket, create_packet, parse_packet

def test_login_packet():
    """Test login packet serialization."""
    # Create login token
    token = LoginToken(
        chain=["test.chain.1", "test.chain.2"],
        client_data="test.client.data"
    )
    
    # Create login packet
    packet = LoginPacket(
        protocol_version=440,
        tokens=token
    )
    
    # Test serialization
    data = packet.serialize()
    assert data
    
    # Test deserialization
    parsed = LoginPacket.deserialize(data)
    assert parsed.protocol_version == 440
    assert len(parsed.tokens.chain) == 2
    assert parsed.tokens.chain[0] == "test.chain.1"
    assert parsed.tokens.chain[1] == "test.chain.2"
    assert parsed.tokens.client_data == "test.client.data"

def test_play_status_packet():
    """Test play status packet serialization."""
    packet = PlayStatusPacket(
        status=PlayStatusPacket.Status.LOGIN_SUCCESS
    )
    
    data = packet.serialize()
    assert data
    
    parsed = PlayStatusPacket.deserialize(data)
    assert parsed.status == PlayStatusPacket.Status.LOGIN_SUCCESS
    
def test_disconnect_packet():
    """Test disconnect packet serialization."""
    packet = DisconnectPacket(
        reason="Test disconnect",
        hide_screen=True
    )
    
    data = packet.serialize()
    assert data
    
    parsed = DisconnectPacket.deserialize(data)
    assert parsed.reason == "Test disconnect"
    assert parsed.hide_screen is True

def test_text_packet():
    """Test text packet serialization."""
    packet = TextPacket(
        type=TextPacket.TextType.CHAT,
        needs_translation=False,
        source="TestPlayer",
        message="Hello world!",
        parameters=[],
        xuid="123456789",
        platform_chat_id="test_platform"
    )
    
    data = packet.serialize()
    assert data
    
    parsed = TextPacket.deserialize(data)
    assert parsed.type == TextPacket.TextType.CHAT
    assert parsed.needs_translation is False
    assert parsed.source == "TestPlayer"
    assert parsed.message == "Hello world!"
    assert parsed.xuid == "123456789"
    assert parsed.platform_chat_id == "test_platform"

def test_network_settings_packet():
    """Test network settings packet serialization."""
    packet = NetworkSettingsPacket(
        compression_threshold=1024,
        compression_algorithm=0,
        client_throttle=True,
        client_throttle_threshold=100,
        client_throttle_scalar=0.5
    )
    
    data = packet.serialize()
    assert data
    
    parsed = NetworkSettingsPacket.deserialize(data)
    assert parsed.compression_threshold == 1024
    assert parsed.compression_algorithm == 0
    assert parsed.client_throttle is True
    assert parsed.client_throttle_threshold == 100
    assert abs(parsed.client_throttle_scalar - 0.5) < 0.0001

def test_full_packet():
    """Test full packet serialization with header."""
    # Create a text packet
    text = TextPacket(
        type=TextPacket.TextType.CHAT,
        needs_translation=False,
        source="TestPlayer",
        message="Hello world!",
        parameters=[],
        xuid="123456789",
        platform_chat_id="test_platform"
    )
    
    # Create full packet
    packet = create_packet(
        packet_id=TextPacket.PACKET_ID,
        sender_id=1,
        client_id=2,
        payload=text
    )
    
    # Serialize
    data = packet.serialize()
    assert data
    
    # Parse back
    parsed = parse_packet(data)
    assert parsed
    assert parsed.packet_id == TextPacket.PACKET_ID
    assert parsed.header.sender_id == 1
    assert parsed.header.client_id == 2
    
    # Check payload
    payload = parsed.payload
    assert isinstance(payload, TextPacket)
    assert payload.type == TextPacket.TextType.CHAT
    assert payload.source == "TestPlayer"
    assert payload.message == "Hello world!"