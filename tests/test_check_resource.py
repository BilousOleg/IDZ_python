import pytest
from unittest.mock import AsyncMock, Mock
from check_resource import check_resource

@pytest.mark.asyncio
async def test_connection_timeout():
  client = Mock()

  client.get = AsyncMock(
    side_effect=TimeoutError("Connection timed out")
  )

  with pytest.raises(TimeoutError):
    await check_resource(
      client,
      "Server_1",
      "https://httpbin.org/delay/1"
    )

  client.get.assert_awaited_once()

@pytest.mark.asyncio
async def test_server_unavailable():
  client = Mock()

  response = Mock()
  response.status_code = 503

  client.get = AsyncMock(return_value=response)

  result = await check_resource(
    client,
    "Server_1",
    "https://httpbin.org/delay/1"
  )

  assert result.status_code == 503
  client.get.assert_awaited_once()

@pytest.mark.asyncio
@pytest.mark.parametrize("response_body", ["", "<html>Invalid HTML"])
async def test_invalid_response_data(response_body):
  client = Mock()

  response = Mock()
  response.status_code = 400
  response.data = response_body

  client.get = AsyncMock(return_value=response)

  result = await check_resource(
    client,
    "Server_1",
    "https://httpbin.org/delay/1"
  )

  assert result.status_code == 400
  assert result.data == response_body

  client.get.assert_awaited_once()