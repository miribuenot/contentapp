import socket

class webAPP:
    def __init__(self, hostname, port):
        hola = "https://img.freepik.com/vector-premium/bocadillo-dialogo-letras-escritura-hola-vintage-negro-beige-vector-grabado-ilustracion-cartel-info-banner-web-grafico-aislado-sobre-fondo-blanco_171932-1276.jpg"
        adios = "https://img.freepik.com/vector-premium/adios-bocadillo-dialogo-dibujado-mano-ilustracion-vectorial-sobre-fondo-blanco_644677-185.jpg"

        self.recursos = {
            "/": "<h1 style='text-align: center;'>Bienvenido al servidor</h1><p style='text-align: center;'><a href='/hola'><img src='" + hola + "' width='400' height='400' style='width: 400px; height: 400px;'/></a> <a href='/adios'><img src='" + adios + "' width='400' height='400' style='width: 400px; height: 400px;'/></a></p>",
            "/hola": "<h1 style='text-align: center;'>Hola mundo</h1>",
            "/adios": "<h1 style='text-align: center;'>Adios mundo</h1>"
        }
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((hostname, port))
        server_socket.listen(5)
        print("Servidor iniciado en http://localhost:{port}/".format(port=port))
        try:
            while True:
                client_socket, address = server_socket.accept()
                print("Conexión establecida con", address)
                req = client_socket.recv(2048).decode('utf8')
                print(req)

                obj = self.analyze(req)
                state, headers, body = self.process(obj)
                resp = "HTTP/1.1 {state} \r\n {headers} \r\n\r\n<html><body>{body} </body></html>".format(state=state, headers=headers, body=body).encode('utf8')
                client_socket.send(resp)
                client_socket.close()
        except KeyboardInterrupt:
            print("Cerrando el servidor...")
            server_socket.close()

    def analyze(self, req ):
        return req.split(' ', 2)[1]

    def process(self, obj):
        if obj  not in self.recursos:
            return "404 Not Found", "", "<p>Recurso no encontrado</p>"
        else:
            return "200 OK", "Location: " + obj, self.recursos[obj]

if __name__ == "__main__":
    app = webAPP("localhost", 1234)