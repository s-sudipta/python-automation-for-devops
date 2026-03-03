import boto3
from datetime import datetime, timedelta

# Cost Explorer client
ce = boto3.client('ce', region_name='us-east-1')

def get_last_7_days_cost():
    end_date = datetime.today().date()
    start_date = end_date - timedelta(days=7)

    start = start_date.strftime("%Y-%m-%d")
    end = end_date.strftime("%Y-%m-%d")

    response = ce.get_cost_and_usage(
        TimePeriod={'Start': start, 'End': end},
        Granularity='DAILY',
        Metrics=['UnblendedCost']
    )

    print(f"\n📊 AWS Billing for Last 7 Days ({start} to {end}):\n")
    for day in response["ResultsByTime"]:
        amount = day["Total"]["UnblendedCost"]["Amount"]
        currency = day["Total"]["UnblendedCost"]["Unit"]
        print(f"➡️ {day['TimePeriod']['Start']} : {amount} {currency}")

get_last_7_days_cost()
