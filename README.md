Assignment 1: Automated Instance Management Using AWS Lambda and Boto3


Step 1 : Create two EC2 instance select t2.micro and AMI as basic Linux

 

Step 2: Add tags to each of the instance , Instance 1 – Action – Auto Stop and Instance 2 Action – Auto Start.
 
 


Step 3: Create Lamba Function with name “ec2-auto-manager”  select environment as “Python 3.14” 

 

Step 4: Create IAM Policy for EC2 Permissions, goto IAM and Create new policy with below permissions.

 

Step 5: Copy below code to Lambda Function.

import boto3
ec2 = boto3.client('ec2')
def lambda_handler(event, context): 
    # Get all instances
    response = ec2.describe_instances()
    stop_instances = []
    start_instances = []
    # Loop through reservations and instances
    for reservation in response['Reservations']:
        for instance in reservation['Instances']:     
            instance_id = instance['InstanceId']
            tags = instance.get('Tags', [])

            for tag in tags:
                if tag['Key'] == 'Action':
                    
                    if tag['Value'] == 'Auto-Stop':
                        stop_instances.append(instance_id)
                    
                    elif tag['Value'] == 'Auto-Start':
                        start_instances.append(instance_id)
    # Stop instances
    if stop_instances:
        print(f"Stopping instances: {stop_instances}")
        ec2.stop_instances(InstanceIds=stop_instances)
    # Start instances
    if start_instances:
        print(f"Starting instances: {start_instances}")
        ec2.start_instances(InstanceIds=start_instances)
    return {
        'statusCode': 200,
        'body': 'EC2 instances processed successfully'
    }


Step 6: Deploy code to Lambda.
 

Step 7: Attach IAM Policy created for EC2 permissions to Lamba Execution Policy.

 

Step 8 : Test the Lamda Function by clicking the Test.

Very Output:
 
{
  "statusCode": 200,
  "body": "EC2 instances processed successfully"
}

The area below shows the last 4 KB of the execution log.

Function Logs:
START RequestId: 02af7cd1-8859-40be-96fd-0b2642b9e9ab Version: $LATEST