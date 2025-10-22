"""Small NBT usage example: create, write and read back a compound tag."""
from python_bedrock.datatypes.minecraft import NBTTag, write_nbt, read_nbt


def main():
    compound = NBTTag(
        tag_type=10,
        name='root',
        value={
            'greeting': NBTTag(8, 'greeting', 'hello'),
            'number': NBTTag(3, 'number', 42)
        }
    )

    data = write_nbt(compound)
    print('NBT bytes length:', len(data))

    parsed, _ = read_nbt(data)
    print('Parsed compound keys:', list(parsed.value.keys()))
    print('Greeting:', parsed.value['greeting'].value)


if __name__ == '__main__':
    main()
