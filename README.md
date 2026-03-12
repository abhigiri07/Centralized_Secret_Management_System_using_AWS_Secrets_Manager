## Centralized Secret Management System using AWS Secrets Manager

### Project Overview

This project demonstrates how to eliminate hardcoded credentials from applications by implementing a centralized and secure secret management system using AWS Secrets Manager and IAM roles.

During many internal security audits, it is commonly found that developers store database passwords inside application configuration files or source code. This creates a major security risk because anyone with access to the repository can see the credentials.

This project solves that problem by securely storing secrets in AWS Secrets Manager and allowing applications running on EC2 to retrieve them dynamically using IAM roles with least-privilege access.

The application does not store any credentials locally or inside the code.

---

### Architecture

Application running on EC2 retrieves secrets securely from AWS Secrets Manager using an IAM Role.

EC2 Instance
↓
IAM Role (Least Privilege Access)
↓
AWS Secrets Manager
↓
Application fetches credentials dynamically

---

### Technologies Used

* AWS EC2
* AWS Secrets Manager
* AWS IAM
* Python
* Boto3 (AWS SDK for Python)
* Linux (Amazon Linux)

---

### Project Structure

```
Centralized_Secret_Management_System_using_AWS_Secrets_Manager
│
├── app_hardcoded.py
├── app_secrets_manager.py
├── iam-policy.json
├── README.md
```

---

## Step 1: Launch EC2 Instance

1. Open AWS Console
2. Navigate to EC2
3. Launch a new instance

Configuration:

Instance Name: secrets-manager-demo
AMI: Amazon Linux 2
Instance Type: t2.micro

Allow SSH access via security group.

Connect to the instance:

```
ssh -i key.pem ec2-user@<public-ip>
```

---

## Step 2: Install Dependencies

Update packages:

```
sudo yum update -y
```

Install Python and pip:

```
sudo yum install python3 -y
sudo yum install python3-pip -y
```

Install required Python libraries:

```
pip3 install boto3
pip3 install mysql-connector-python
```

---

## Step 3: Demonstrate Hardcoded Secret (Insecure)

Create the application file:

```
nano app_hardcoded.py
```

Example code:

```python
import mysql.connector

db_user = "admin"
db_password = "MyHardcodedPassword123"

print("Connecting to database...")

print("Username:", db_user)
print("Password:", db_password)

print("Application connected successfully")
```

Run the application:

```
python3 app_hardcoded.py
```

This demonstrates the insecure approach where credentials are stored directly inside the source code.

---

## Step 4: Store Secret in AWS Secrets Manager

Navigate to AWS Console.

Open **Secrets Manager**.

Click **Store a new secret**.

Choose:

Other type of secret

Add key/value pairs:

username : admin
password : StrongPassword123

Secret name:

```
prod/database/credentials
```

Save the secret.

---

## Step 5: Create IAM Policy (Least Privilege)

Navigate to IAM → Policies → Create Policy.

Select JSON and use the following:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "secretsmanager:GetSecretValue"
      ],
      "Resource": "*"
    }
  ]
}
```

Policy Name:

SecretsManagerReadPolicy

---

## Step 6: Create IAM Role for EC2

Navigate to IAM → Roles → Create Role.

Select:

AWS Service → EC2

Attach the policy:

SecretsManagerReadPolicy

Role Name:

EC2-SecretsManager-Role

---

## Step 7: Attach IAM Role to EC2 Instance

Go to EC2 Console.

Select your instance.

Actions → Security → Modify IAM Role.

Attach:

EC2-SecretsManager-Role

Now the EC2 instance can securely retrieve secrets without storing AWS access keys.

---

## Step 8: Modify Application to Fetch Secrets Securely

Create the new application:

```
nano app_secrets_manager.py
```

Example code:

```python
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

print("Fetched credentials from AWS Secrets Manager")

print("Username:", username)
print("Password:", password)
```

Run the application:

```
python3 app_secrets_manager.py
```

The application now retrieves credentials securely from AWS Secrets Manager.

---

## Security Validation

Verify that:

* No credentials are stored inside the code
* No AWS access keys exist on the server
* Secrets are accessed only through IAM roles

Check IAM role attached to instance:

```
curl http://169.254.169.254/latest/meta-data/iam/security-credentials/
```

---

## Why Secret Rotation Matters

Secret rotation improves security by automatically updating credentials after a defined time interval.

Benefits:

* Reduces risk of compromised credentials
* Limits long-term exposure
* Supports compliance requirements
* Eliminates manual password updates

AWS Secrets Manager supports automatic rotation using AWS Lambda.

---

## Security Improvements

Before Implementation

* Database passwords stored in source code
* Credentials exposed in repositories
* No centralized management
* Difficult to rotate passwords

After Implementation

* Secrets stored securely in AWS Secrets Manager
* Access controlled using IAM roles
* No credentials stored in application code
* Supports automatic secret rotation
* Follows DevSecOps best practices

---

