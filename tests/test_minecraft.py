"""Tests for Minecraft data types."""
import pytest
from python_bedrock.datatypes.minecraft import UUID, NBTTag, NBTEndTag, ByteRotation, read_nbt, write_nbt, read_nbt_le, write_nbt_le

def test_uuid():
    """Test UUID serialization."""
    # Test creation and serialization
    original = UUID.from_string("550e8400-e29b-41d4-a716-446655440000")
    data = original.to_bytes()
    assert len(data) == 16
    
    # Test deserialization
    result, size = UUID.from_bytes(data)
    assert size == 16
    assert str(result) == str(original)
    
    # Test error handling
    with pytest.raises(ValueError):
        UUID.from_bytes(b"too short")

def test_nbt_end_tag():
    """Test NBT end tag."""
    tag = NBTEndTag()
    data = tag.to_bytes()
    assert data == b'\x00'
    
    result, size = NBTEndTag.from_bytes(data)
    assert size == 1
    assert isinstance(result, NBTEndTag)

def test_nbt_primitive_types():
    """Test NBT primitive type serialization."""
    test_cases = [
        (1, "byte", 127),  # Byte
        (2, "short", 32767),  # Short
        (3, "int", 2147483647),  # Int
        (4, "long", 9223372036854775807),  # Long
        (5, "float", 3.14159),  # Float
        (6, "double", 3.14159265359),  # Double
        (8, "string", "Hello, World!")  # String
    ]
    
    for tag_type, name, value in test_cases:
        # Create and serialize
        original = NBTTag(tag_type=tag_type, name=name, value=value)
        data = write_nbt(original)
        
        # Deserialize and compare
        result, size = read_nbt(data)
        assert result.tag_type == tag_type
        assert result.name == name
        if tag_type in (5, 6):  # Float/Double
            assert abs(result.value - value) < 0.00001
        else:
            assert result.value == value

def test_nbt_compound():
    """Test NBT compound tag."""
    # Create a compound tag
    compound = NBTTag(
        tag_type=10,
        name="root",
        value={
            "byte": NBTTag(1, "byte", 127),
            "string": NBTTag(8, "string", "test"),
            "nested": NBTTag(10, "nested", {
                "number": NBTTag(3, "number", 12345)
            })
        }
    )
    
    # Serialize
    data = write_nbt(compound)
    
    # Deserialize and verify
    result, size = read_nbt(data)
    assert result.tag_type == 10
    assert result.name == "root"
    assert result.value["byte"].value == 127
    assert result.value["string"].value == "test"
    assert result.value["nested"].value["number"].value == 12345

def test_byte_rotation():
    """Test byte rotation conversions."""
    test_cases = [
        (0.0, 0),
        (90.0, 64),
        (180.0, 128),
        (270.0, 192),
        (360.0, 0),
        (45.0, 32),
    ]
    
    for degrees, byte_value in test_cases:
        # Test float to byte
        assert ByteRotation.from_float(degrees) == byte_value
        
        # Test byte to float (allowing small float comparison error)
        converted = ByteRotation.to_float(byte_value)
        assert abs(converted - degrees) < 0.1

def test_nbt_endianness():
    """Test NBT little/big endian serialization."""
    # Create a tag with values sensitive to endianness
    tag = NBTTag(3, "test", 12345)  # Int
    
    # Test little-endian
    le_data = write_nbt_le(tag)
    le_result, _ = read_nbt_le(le_data)
    assert le_result.value == 12345
    
    # Test big-endian
    be_data = write_nbt(tag, little_endian=False)
    be_result, _ = read_nbt(be_data, little_endian=False)
    assert be_result.value == 12345
    
    # Verify different encodings
    assert le_data != be_data