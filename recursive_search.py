import asyncio
import os

async def recursive_search(path, extension, stop_event, results):
  """
  Рекурсивно шукає файли.
  results - список, куди додаються знайдені шляхи.
  """
  print(f"[Пошук] Розпочато сканування: {path}")

  for root, dirs, files in os.walk(path):
    if stop_event.is_set():
      print("[Пошук] Отримано сигнал зупинки. Перериваємося...")
      break

    for file in files:
      if file.endswith(extension):
        full_path = os.path.join(root, file)
        results.append(full_path)

    await asyncio.sleep(0.01)