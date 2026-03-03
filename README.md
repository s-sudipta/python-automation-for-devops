# AWS Billing Automation for DevOps

A Python automation tool that retrieves AWS billing information for different time periods using the AWS Cost Explorer API.

## Overview

This project provides simple scripts to check your AWS costs for:

- Last day
- Last 7 days
- Last 3 months

## Features

- Retrieve daily AWS billing costs
- Support for multiple time periods
- Easy-to-use command-line scripts
- Real-time cost data from AWS Cost Explorer API

## Prerequisites

- Python 3.6 or higher
- AWS account with appropriate IAM permissions
- AWS CLI configured with valid credentials
- boto3 library

## Installation

1. Clone or download this repository
2. Install required dependencies:

   ```bash
   pip install boto3
   ```

3. Configure AWS credentials:
   ```bash
   aws configure
   ```
   This will prompt you to enter your AWS Access Key ID and Secret Access Key.

## Usage

### Get Yesterday's Cost

```bash
python awsbill_lastday.py
```

### Get Last 7 Days Cost

```bash
python awsbill_last7days.py
```

### Get Last 3 Months Cost

```bash
python awsbill_last3months.py
```

## Requirements

- **boto3**: AWS SDK for Python

## Configuration

The scripts use the AWS Cost Explorer API with the following settings:

- Region: us-east-1 (default)
- Granularity: DAILY
- Metrics: UnblendedCost

## IAM Permissions

Ensure your AWS user has the following permissions:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": ["ce:GetCostAndUsage"],
      "Resource": "*"
    }
  ]
}
```

## Contributing

Feel free to fork this repository and submit pull requests for any improvements.
