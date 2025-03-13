import socket

from webApp import webApp

hola = "https://img.freepik.com/vector-premium/bocadillo-dialogo-letras-escritura-hola-vintage-negro-beige-vector-grabado-ilustracion-cartel-info-banner-web-grafico-aislado-sobre-fondo-blanco_171932-1276.jpg"
adios = "https://img.freepik.com/vector-premium/adios-bocadillo-dialogo-dibujado-mano-ilustracion-vectorial-sobre-fondo-blanco_644677-185.jpg"


class contentApp(webApp):
    def __init__(self, hostname, port):
        self.recursos = {
            "/": "<h1 style='text-align: center;'>Bienvenido al servidor</h1><p style='text-align: center;'><a href='/hola'><img src='" + hola + "' width='400' height='400' style='width: 400px; height: 400px;'/></a> <a href='/adios'><img src='" + adios + "' width='400' height='400' style='width: 400px; height: 400px;'/></a></p>",
            "/hola": "<h1 style='text-align: center;'>Hola mundo</h1>",
            "/adios": "<h1 style='text-align: center;'>Adios mundo</h1>"
        }
        super().__init__(hostname, port)

    def parse(self, req ):
        return req.split(' ', 2)[1]

    def process(self, obj):
        if obj  not in self.recursos:
            return "404 Not Found", "", "<p>Recurso no encontrado</p>"
        else:
            return "200 OK", "Location: " + obj, self.recursos[obj]

if __name__ == "__main__":
    app = contentApp("localhost", 1234)