import time
import grpc
from concurrent import futures
import redis
import json

import inventarios_pb2
import inventarios_pb2_grpc

cache = redis.Redis(host='redis', port=6379, db=0, decode_responses=True)


class InventarioServicer(inventarios_pb2_grpc.InventarioServiceServicer):
    def ObtenerProducto(self, request, context):
        producto_id = request.id
        print(f"[Inventario] Petición recibida para el producto ID: {producto_id}")

        producto_cacheado = cache.get(producto_id)

        if producto_cacheado:
            print(f"[CACHE HIT] Producto {producto_id} encontrado en Redis.")
            datos = json.loads(producto_cacheado)
          
            return inventarios_pb2.ProductoResponse(
                id=datos['id'],
                nombre=datos['nombre'],
                stock=datos['stock'],
                descripcion=datos['descripcion']
            )

        print(f"[CACHE MISS] Producto {producto_id} no está en Redis. Consultando BD (Simulado 2s)...")
        time.sleep(2)  

        datos_bd = {
            "id": producto_id,
            "nombre": f"Producto Premium {producto_id}",
            "stock": 42,
            "descripcion": "Este dato vino desde la base de datos relacional."
        }

        cache.setex(producto_id, 30, json.dumps(datos_bd))
        print(f"[Inventario] Producto {producto_id} guardado en Redis por 30 segundos.")

       
        return inventarios_pb2.ProductoResponse(
            id=datos_bd['id'],
            nombre=datos_bd['nombre'],
            stock=datos_bd['stock'],
            descripcion=datos_bd['descripcion']
        )

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
  
    inventarios_pb2_grpc.add_InventarioServiceServicer_to_server(InventarioServicer(), server)
    server.add_insecure_port('[::]:50051')
    print("[Inventario] Servidor gRPC corriendo en el puerto 50051...")
    server.start()
    server.wait_for_termination()

if __name__ == '__main__':
    serve()