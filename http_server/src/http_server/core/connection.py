import socket
import threading

from http_server.core.request_parser import HttpRequest
from http_server.core.stream_request_parser import HttpRequestBuilder



class ClientHandlerThread(threading.Thread):
	def __init__(self, client_socket, client_address):
		super().__init__()
		self.client_socket = client_socket
		self.client_address = client_address

	def run(self):
		print(f"[NEW CONNECTION] {self.client_address} connected.")
		builder = HttpRequestBuilder(self.client_socket)
		try:
			for request in builder.parse():
				print(f"[REQUEST] {request.method} {request.path} {request.version}")

		except ConnectionResetError:
			print(f"[ERROR] Connection forcibly closed by {self.client_address}.")
		except Exception as e:
			print(f"[ERROR] Exception handling client {self.client_address}: {e}")
		finally:
			# Clean up the socket connection when the thread exit loop terminates
			self.client_socket.close()
			print(f"[CLOSED] Cleaned up resources for {self.client_address}.")

class ThreadedSocketServer:
    """
    The main server class that binds to a port and listens for incoming connections.
    """
    def __init__(self, host='127.0.0.1', port=65432):
        self.host = host
        self.port = port
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        # Reuse address to prevent 'Address already in use' errors on restart
        self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.is_running = False

    def start(self):
        try:
            self.server_socket.bind((self.host, self.port))
            self.server_socket.listen()
            self.is_running = True
            print(f"[SERVER STARTED] Listening on {self.host}:{self.port}")
            
            while self.is_running:
                # Wait for an incoming client connection (blocking call)
                client_sock, client_addr = self.server_socket.accept()
                
                # Spin up a custom thread to handle this specific client
                client_handler = ClientHandlerThread(client_sock, client_addr)
                
                # Setting daemon=True ensures threads terminate if the main script exits
                client_handler.daemon = True 
                client_handler.start()
                
                print(f"[ACTIVE CONNECTIONS] {threading.active_count() - 1}")
                
        except KeyboardInterrupt:
            print("\n[SERVER SHUTTING DOWN] Received interrupt.")
        except Exception as e:
            print(f"[SERVER ERROR] {e}")
        finally:
            self.stop()

    def stop(self):
        self.is_running = False
        self.server_socket.close()
        print("[SERVER STOPPED] Socket closed.")

if __name__ == "__main__":
    server = ThreadedSocketServer(host='127.0.0.1', port=65432)
    server.start()
