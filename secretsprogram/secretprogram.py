import sys

# Use this code snippet in your app.
# If you need more information about configurations
# or implementing the sample code, visit the AWS docs:
# https://aws.amazon.com/developer/language/python/

import json
import boto3
from botocore.exceptions import ClientError


def get_secret():

    secret_name = "RDS-afeefa-db"
    region_name = "ap-southeast-2"

    # Create a Secrets Manager client
    session = boto3.session.Session()
    client = session.client(
        service_name='secretsmanager',
        region_name=region_name
    )

    try:
        get_secret_value_response = client.get_secret_value(
            SecretId=secret_name
        )
        
        # Convert JSON string into a dictionary
        secret = json.loads(get_secret_value_response['SecretString'])
        
        # Mask all the character except the last two
        masked_secret = {
            key: "*" * max(0,len(str(value)) - 2) + str(value)[-2:]
            for key, value in secret.items()
        }
        
        # Print the masked secret
        print("Masked secret:", json.dumps(masked_secret, indent=4))
        
    except ClientError as e:
        # For a list of exceptions thrown, see
        # https://docs.aws.amazon.com/secretsmanager/latest/apireference/API_GetSecretValue.html
        print("Unable to retrieve the secret from AWS Secrets Manager.")
        raise e
    
get_secret()