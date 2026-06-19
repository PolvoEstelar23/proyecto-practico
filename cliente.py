import requests

url = "http://127.0.0.1:8000/api/categorias/"

data = {
    "nombre": "Comida Mexicana",
    "descripcion": "Platillos tradicionales"
}

respuesta = requests.post(
    url,
    json=data
)

print("POST:")
print(respuesta.json())

respuesta = requests.get(url)

print("\nGET:")
print(respuesta.json())