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