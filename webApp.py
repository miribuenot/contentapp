import socket

class webApp:
    def __init__ (self, hostname, port):

        server_socket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((hostname, port))

        server_socket.listen(5)

        print("Servidor iniciado en http://localhost:{port}/".format(port=port))
        try:
            while True:
                (recvSocket, address) = server_socket.accept()
                print("Conexión establecida con", address)
                req = recvSocket.recv(8*1024).decode('utf8')
                print(req)
                parsedReq = self.parse(req)
                (state, headers, body) = self.process(parsedReq)
                print("Answering back...")
                resp = "HTTP/1.1 {state} \r\n {headers} \r\n\r\n<html><body>{body} </body></html>".format(state=state, headers=headers, body=body).encode('utf8')
                recvSocket.send(resp)
                recvSocket.close()
        except KeyboardInterrupt:
            print("Cerrando el servidor...")
            server_socket.close()


    def parse (self, request):
        print("Parse: Returning None")
        return None

    def process (self, parsedRequest):

        print("Process: Returning 200 OK message")
        return ("200 OK", "<html><body><h1> Funciona!</h1></body></html>")


if __name__ == "__main__":
    app = WebApp("localhost", 1234)
