from python_bedrock.datatypes.minecraft import ByteRotation


def test_rotations():
    angles = [0.0, 45.0, 90.0, 180.0, 270.0, 359.9, 360.0]
    for a in angles:
        b = ByteRotation.from_float(a)
        # direct to_float may return original angle if called after from_float
        got = ByteRotation.to_float(b)
        # allow wrapping: consider angles equal modulo 360
        diff = abs(((got - a + 180) % 360) - 180)
        assert diff < 0.5
