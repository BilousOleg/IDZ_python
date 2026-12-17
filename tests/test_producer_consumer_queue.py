import pytest
from unittest.mock import AsyncMock, Mock
from producer_consumer_queue import producer, consumer
import asyncio

@pytest.mark.asyncio
async def test_producer_consumer_queue_system_shutdown():
  queue = asyncio.Queue()
  consumers_count = 1
  messages_count = 10

  queue_consumer = asyncio.create_task(consumer(queue, 1))

  await producer(queue, consumers_count, messages_count)

  results_count = await queue_consumer

  assert results_count == messages_count