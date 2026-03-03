import boto3
from datetime import datetime, timedelta

# Cost Explorer client
ce = boto3.client('ce', region_name='us-east-1')

def get_yesterdays_cost():
    today = datetime.today().date()
    yesterday = today - timedelta(days=1)

    start = yesterday.strftime("%Y-%m-%d")
    end = today.strftime("%Y-%m-%d")  # End is exclusive in CE API

    response = ce.get_cost_and_usage(
        TimePeriod={'Start': start, 'End': end},
        Granularity='DAILY',
        Metrics=['UnblendedCost']
    )

    print(f"\n📊 AWS Billing for Yesterday ({start}):\n")
    for day in response["ResultsByTime"]:
        amount = day["Total"]["UnblendedCost"]["Amount"]
        currency = day["Total"]["UnblendedCost"]["Unit"]
        print(f"➡️ {day['TimePeriod']['Start']} : {amount} {currency}")

get_yesterdays_cost()
