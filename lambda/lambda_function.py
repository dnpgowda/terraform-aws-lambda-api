import json
import boto3
import uuid

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("ArraySortLogsTF")


def lambda_handler(event, context):
    try:
        # ✅ Handle both direct invocation & API Gateway (v2.0)
        body = event.get("body")

        if isinstance(body, str):
            body = json.loads(body)

        if not body or "array" not in body:
            return {
                "statusCode": 400,
                "body": json.dumps({"error": "Missing 'array' in request"})
            }

        arr = body["array"]

        # ✅ Validate input type
        if not isinstance(arr, list):
            return {
                "statusCode": 400,
                "body": json.dumps({"error": "Array must be a list"})
            }

        # ✅ Validate: only 2-digit repeated digits (11, 22, ..., 99)
        for num in arr:
            if not isinstance(num, int) or num < 10 or num > 99 or (num % 11 != 0):
                return {
                    "statusCode": 400,
                    "body": json.dumps({
                        "error": "Only repeated 2-digit numbers allowed (11, 22, ..., 99)"
                    })
                }

        # ✅ Sort array
        sorted_arr = sorted(arr)

        # ✅ Generate request ID
        request_id = str(uuid.uuid4())

        # ✅ Store in DynamoDB
        table.put_item(
            Item={
                "requestId": request_id,
                "input": arr,
                "output": sorted_arr
            }
        )

        # ✅ Success response (with headers for API Gateway)
        return {
            "statusCode": 200,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps({
                "requestId": request_id,
                "sorted_array": sorted_arr
            })
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({
                "error": str(e)
            })
        }