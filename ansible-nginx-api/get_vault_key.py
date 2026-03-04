python3 - <<EOF
import hvac, os
client = hvac.Client(url='http://127.0.0.1:8200', token=os.environ['VAULT_TOKEN'])
key = client.secrets.kv.v2.read_secret_version(path='aws-key', mount_point='secret')['data']['data']['private_key']
with open('/tmp/aws_key.pem', 'w') as f:
    f.write(key)
EOF
