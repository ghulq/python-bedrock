import zlib
from python_bedrock.transforms.framer import Framer


class DummyClient:
    def __init__(self):
        self.batchHeader = None
        self.compressionAlgorithm = 'deflate'
        self.compressionLevel = 6
        self.compressionThreshold = 10
        class Features: compressorInHeader = True
        self.features = Features()
        self.compressionHeader = 0
        self.compressionReady = True


def test_add_and_get_packets_simple():
    f = Framer()
    f.addEncodedPacket(b'hello')
    f.addEncodedPacket(b'world')
    buf = f.getBuffer()
    # encode should not compress by default since writeCompressor False
    assert buf != b''
    packets = Framer.getPackets(buf)
    assert packets == [b'hello', b'world']


def test_encode_with_compression_header():
    client = DummyClient()
    f = Framer(client)
    # add packets to exceed threshold to trigger compression
    f.addEncodedPackets([b'a' * 20])
    out = f.encode()
    # header present: batch header not set so first byte is compressor id (we set writeCompressor True)
    # since batchHeader is None, header bytes are only compressor byte
    # But our implementation sets writeCompressor based on client.compressionReady True
    assert out != b''
    # Ensure decompressing the body yields original concatenated packets
    # find compressor byte index: 0 if batchHeader is None and writeCompressor True
    comp_id = out[0]
    body = out[1:]
    decompressed = Framer.decompress(comp_id, body)
    packets = Framer.getPackets(decompressed)
    assert packets == [b'a' * 20]
