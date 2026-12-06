"""Generate public synthetic X.509 fixtures; private keys remain in memory only.

Optional maintainer tool requiring cryptography. Scanner tests use the committed
public certificates and do not require Python/cryptography or network access.
"""
from pathlib import Path
from datetime import datetime,timezone
from cryptography import x509
from cryptography.hazmat.primitives import hashes,serialization
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.x509.oid import NameOID
out=Path(__file__).resolve().parents[1]/'plugins/pqc-migrator/test/fixtures/ec-certificates'
out.mkdir(parents=True,exist_ok=True)
issuer=ec.generate_private_key(ec.SECP256R1())
for name,curve,ca in [('p256-ca',ec.SECP256R1(),True),('p256-leaf',ec.SECP256R1(),False),('p384-ca',ec.SECP384R1(),True),('p384-leaf-signed-by-p256',ec.SECP384R1(),False),('k256-ca',ec.SECP256K1(),True)]:
 key=ec.generate_private_key(curve)
 dn=x509.Name([x509.NameAttribute(NameOID.COMMON_NAME,'Synthetic '+name+' not for deployment')])
 cert=(x509.CertificateBuilder().subject_name(dn).issuer_name(x509.Name([x509.NameAttribute(NameOID.COMMON_NAME,'Synthetic test issuer')])).public_key(key.public_key()).serial_number(x509.random_serial_number()).not_valid_before(datetime(2026,1,1,tzinfo=timezone.utc)).not_valid_after(datetime(2030,1,1,tzinfo=timezone.utc)).add_extension(x509.BasicConstraints(ca=ca,path_length=None),critical=True).sign(issuer,hashes.SHA256()))
 (out/(name+'.pem')).write_bytes(cert.public_bytes(serialization.Encoding.PEM))
print('Generated five public test certificates; no private keys persisted.')
