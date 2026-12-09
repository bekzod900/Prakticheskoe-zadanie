# Generated descriptor module for this coursework.
from google.protobuf import descriptor_pool as _descriptor_pool
from google.protobuf.internal import builder as _builder

DESCRIPTOR = _descriptor_pool.Default().AddSerializedFile(b'\n\x15profile_evolved.proto\x12\nprofile_v2"$\n\x07Address\x12\x0c\n\x04city\x18\x01 \x01(\t\x12\x0b\n\x03zip\x18\x02 \x01(\t"\x8a\x01\n\x07Profile\x12\n\n\x02id\x18\x01 \x01(\x05\x12\x0c\n\x04name\x18\x02 \x01(\t\x12\x0b\n\x03age\x18\x03 \x01(\x05\x12\x12\n\nis_student\x18\x04 \x01(\x08\x12\x0f\n\x07courses\x18\x05 \x03(\t\x12$\n\x07address\x18\x06 \x01(\x0b2\x13.profile_v2.Address\x12\r\n\x05email\x18\x07 \x01(\tb\x06proto3')
_builder.BuildMessageAndEnumDescriptors(DESCRIPTOR, globals())
_builder.BuildTopDescriptorsAndMessages(DESCRIPTOR, __name__, globals())
