import asyncio
import sys
sys.path.insert(0, '.')

import python_bedrock as ppt

def test_imports():
    assert hasattr(ppt, 'createClient')
    assert hasattr(ppt, 'createServer')

import pytest

@pytest.mark.asyncio
async def test_server_listen():
    srv = ppt.createServer('127.0.0.1', 0)
    # do not actually bind in test environment
    assert srv is not None
