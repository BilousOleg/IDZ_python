import asyncio
import random

async def producer(q, consumers_count, messages_count):
  for i in range(messages_count):
    await q.put(f"Log message №{i + 1}")
    await asyncio.sleep(random.uniform(0.1, 0.3))
  
  for _ in range(consumers_count):
    await q.put(None)

async def consumer(q, consumer_id):
  processed_count = 0

  while True:
    task = await q.get()

    if task is None:
      print(f"[Consumer {consumer_id}] Ending work")
      q.task_done()
      break

    print(f"[Consumer {consumer_id}] Working on {task}")
    await asyncio.sleep(0.5)

    processed_count += 1
    q.task_done()

  return processed_count