"""Demonstrate creating a packet and serializing/deserializing it."""
from python_bedrock.datatypes.packets import create_packet, TextPacket, Packet

def main():
    text = TextPacket(
        type=TextPacket.TextType.CHAT,
        needs_translation=False,
        source='Example',
        message='Hello from example',
        parameters=[],
        xuid='',
        platform_chat_id=''
    )

    packet = create_packet(packet_id=TextPacket.PACKET_ID, sender_id=1, client_id=1, payload=text)
    data = packet.serialize()
    print('Serialized packet length:', len(data))

    parsed = Packet.deserialize(data, TextPacket)
    print('Parsed payload message:', parsed.payload.message)


if __name__ == '__main__':
    main()
