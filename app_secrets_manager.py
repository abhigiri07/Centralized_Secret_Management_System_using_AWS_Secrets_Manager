import boto3
import json

secret_name = "prod/database/credentials"
region_name = "us-east-1"

client = boto3.client(
    service_name='secretsmanager',
    region_name=region_name
)

response = client.get_secret_value(
    SecretId=secret_name
)

secret = response['SecretString']

secret_dict = json.loads(secret)

username = secret_dict['username']
password = secret_dict['password']

print("Fetched credentials from Secrets Manager")

print("Username:", username)
print("Password:", password)