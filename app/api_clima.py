import requests

def obtener_clima(ciudad, api_key):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={ciudad}&appid={api_key}&units=metric"
    
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        clima = {
            "ciudad": data["name"],
            "temperatura": data["main"]["temp"],
            "humedad": data["main"]["humidity"],
            "descripcion": data["weather"][0]["description"],
        }
        return clima
    else:
        return {"error": "No se pudo obtener el clima"}

# Ejemplo de uso
api_key = "17fce9b8b23160d655479cd50d2fda15"
ciudad = "Ciudad de México"
clima = obtener_clima(ciudad, api_key)
print(clima)
