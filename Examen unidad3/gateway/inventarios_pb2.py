
"""Generated protocol buffer code."""
from google.protobuf import descriptor as _descriptor
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf import runtime_version as _runtime_version
from google.protobuf import symbol_database as _symbol_database
from google.protobuf.internal import builder as _builder
_runtime_version.ValidateProtobufRuntimeVersion(
    _runtime_version.Domain.PUBLIC,
    6,
    33,
    5,
    '',
    'inventarios.proto'
)


_sym_db = _symbol_database.Default()




DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n\x11inventarios.proto\x12\ninventario\"\x1d\n\x0fProductoRequest\x12\n\n\x02id\x18\x01 \x01(\t\"R\n\x10ProductoResponse\x12\n\n\x02id\x18\x01 \x01(\t\x12\x0e\n\x06nombre\x18\x02 \x01(\t\x12\r\n\x05stock\x18\x03 \x01(\x05\x12\x13\n\x0b\x64\x65scripcion\x18\x04 \x01(\t2a\n\x11InventarioService\x12L\n\x0fObtenerProducto\x12\x1b.inventario.ProductoRequest\x1a\x1c.inventario.ProductoResponseb\x06proto3')

_globals = globals()
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, _globals)
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, 'inventarios_pb2', _globals)
if not _descriptor._USE_C_DESCRIPTORS:
  DESCRIPTOR._loaded_options = None
  _globals['_PRODUCTOREQUEST']._serialized_start=33
  _globals['_PRODUCTOREQUEST']._serialized_end=62
  _globals['_PRODUCTORESPONSE']._serialized_start=64
  _globals['_PRODUCTORESPONSE']._serialized_end=146
  _globals['_INVENTARIOSERVICE']._serialized_start=148
  _globals['_INVENTARIOSERVICE']._serialized_end=245

