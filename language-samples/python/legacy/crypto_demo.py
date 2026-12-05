# Deliberate weak digest; standard library only, no network.
import hashlib
assert hashlib.md5(b'abc').hexdigest() == '900150983cd24fb0d6963f7d28e17f72'
print('Python legacy demo passed')
