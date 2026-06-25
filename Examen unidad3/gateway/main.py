from fastapi import FastAPI, HTTPException
import grpc
import os

# Importamos los archivos generados con la "s"
import inventarios_pb2
import inventarios_pb2_grpc

app = FastAPI(title="API Gateway Distribuido")

# Apuntamos al contenedor 'inventario' (o 'inventarios', según tu docker-compose)
INVENTARIO_HOST = os.getenv("INVENTARIO_HOST", "inventario:50051")

@app.get("/productos/{id}")
def obtener_producto(id: str):
    try:
        with grpc.insecure_channel(INVENTARIO_HOST) as channel:
            # Corregido con "s"
            stub = inventarios_pb2_grpc.InventarioServiceStub(channel)
            
            # Corregido con "s"
            peticion = inventarios_pb2.ProductoRequest(id=id)
            
            respuesta = stub.ObtenerProducto(peticion)
            
            return {
                "id": respuesta.id,
                "nombre": respuesta.nombre,
                "stock": respuesta.stock,
                "descripcion": respuesta.descripcion
            }
            
    except grpc.RpcError as e:
        raise HTTPException(status_code=500, detail=f"Error en comunicación gRPC: {e.details()}")