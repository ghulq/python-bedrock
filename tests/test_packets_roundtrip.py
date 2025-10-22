from python_bedrock.datatypes.packets import create_packet, LoginPacket, LoginToken, Packet


def test_packet_roundtrip():
    # Provide a minimal LoginToken instance so serialization works
    token = LoginPacket(protocol_version=1234, tokens=LoginToken(chain=[], client_data=""))
    pkt = create_packet(packet_id=LoginPacket.PACKET_ID, sender_id=1, client_id=2, payload=token)
    data = pkt.serialize()
    parsed = Packet.deserialize(data, LoginPacket)
    assert parsed.header.packet_id == pkt.header.packet_id
    assert isinstance(parsed.payload, LoginPacket)
    assert parsed.payload.protocol_version == 1234
