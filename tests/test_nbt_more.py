import pytest
from python_bedrock.datatypes.minecraft import NBTTag, read_nbt, write_nbt


def test_nbt_list_of_ints_and_bytearray():
    # Create a list tag of ints
    int_tags = [NBTTag(3, "", i) for i in (1, 2, 3, 256)]
    list_tag = NBTTag(9, "mylist", int_tags)
    data = write_nbt(list_tag)
    result, _ = read_nbt(data)
    assert result.tag_type == 9
    assert isinstance(result.value, list)
    assert all(isinstance(i, NBTTag) for i in result.value)
    assert [t.value for t in result.value] == [1, 2, 3, 256]

    # Byte array
    ba = NBTTag(7, "bytes", b"\x01\x02\x03")
    data = write_nbt(ba)
    r, _ = read_nbt(data)
    assert r.tag_type == 7
    assert r.value == b"\x01\x02\x03"
