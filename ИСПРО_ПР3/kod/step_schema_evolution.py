# Демонстрация обратной совместимости: старый профиль без email читается новой схемой.
import profile_pb2
import profile_evolved_pb2
from data import PROFILE

old = profile_pb2.Profile()
old.id = PROFILE["id"]
old.name = PROFILE["name"]
old.age = PROFILE["age"]
old.is_student = PROFILE["is_student"]
old.courses.extend(PROFILE["courses"])
old.address.city = PROFILE["address"]["city"]
old.address.zip = PROFILE["address"]["zip"]
old_bytes = old.SerializeToString()  # версия 1: email отсутствует

new = profile_evolved_pb2.Profile()
new.ParseFromString(old_bytes)
print("Имя:", new.name)
print("Email (новое поле):", repr(new.email))
assert new.email == ""
print("Обратная совместимость проверена успешно!")
