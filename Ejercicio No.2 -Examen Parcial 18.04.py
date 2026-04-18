#Ejercicio No.2 - Examen Parcial 18.04.2026
import requests

def obtener_nombre_pokemon(nombre):
    url =f"https://pokeapi.co/api/v2/pokemon?limit=20{nombre}"
     
    respuesta = requests.get(url)
    
    if respuesta.status_code == 200:
        nombre = respuesta.json()
        print("Lista de Pókemon: \n")
        for pokemon in nombre['results']:
            if(pokemon['name'].startswith("b")):
              print(f"Nombre: {pokemon['name']} -> [ESPECIAL] {pokemon['name']}")
            else:
                print(f"Nombre: {pokemon['name']}")
    else:
        print("Error al conectar con PokeAPI")

obtener_nombre_pokemon(all)