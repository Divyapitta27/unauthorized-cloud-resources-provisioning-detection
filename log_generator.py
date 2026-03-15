import pandas as pd
import random
from datetime import datetime, timedelta

def generate_logs(n=500):

    users = ["admin1", "dev1", "dev2", "intern1", "analyst1"]
    roles = ["Admin", "Developer", "Intern", "Analyst"]
    resources = ["EC2", "S3", "RDS"]
    instances = ["t2.micro", "t3.small", "g4dn.xlarge"]
    regions = ["us-east-1", "us-west-2", "ap-south-1"]

    data = []

    for _ in range(n):

        user = random.choice(users)
        role = random.choice(roles)
        resource = random.choice(resources)
        instance = random.choice(instances)
        region = random.choice(regions)

        if instance == "g4dn.xlarge":
            cost = random.uniform(2.5, 4.0)
        else:
            cost = random.uniform(0.01, 0.5)

        timestamp = datetime.now() - timedelta(minutes=random.randint(0, 5000))

        data.append([
            timestamp, user, role,
            resource, instance,
            cost, region
        ])

    columns = ["timestamp","user","role","resource_type",
               "instance_type","cost","region"]

    return pd.DataFrame(data, columns=columns)