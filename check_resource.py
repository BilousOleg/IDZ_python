async def check_resource(client, name, url):
  print(f"--- Перевірка ресурсу {name} почалася ---")
  response = await client.get(url)
  print(f"--- Ресурс {name} перевірено (Статус: {response.status_code})---")

  return response