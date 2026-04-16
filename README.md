# 📦 Terraform AWS Lambda API – Project Task 1

## 🚀 Project Overview

This project implements a **serverless API** on AWS that:

- Accepts an array of **repeated 2-digit numbers**
- Returns a **sorted array**
- Stores request/response logs in **DynamoDB**

The infrastructure is fully automated using **Terraform**, and all operations are performed via the **terminal (CLI)**.

---

## 🎯 Objective

- Build a serverless API using:
  - AWS Lambda
  - API Gateway
  - DynamoDB
- Automate infrastructure using Terraform
- Ensure complete lifecycle:
  - Provision → Test → Destroy

---

## 🏗️ Architecture

Client (Postman / curl)
        ↓
API Gateway (POST endpoint)
        ↓
AWS Lambda (Python function)
        ↓
DynamoDB (stores request + response)

---

## ⚙️ Prerequisites

### 1. AWS CLI
```bash
aws configure --profile deepdusttaskone
```

### 2. Terraform
```bash
terraform -v
```

### 3. Python
```bash
python3 --version
```

### 4. Region
```
ap-south-1
```

---

## 📂 Project Structure

```
terraform-aws-lambda-api/
│
├── main.tf
├── variables.tf
├── outputs.tf
├── lambda_function.py
├── provider.tf
├── iam.tf
├── api_gateway.tf
├── dynamodb.tf
├── lambda.tf
├── zip/
└── README.md
```

---

## 🧠 Lambda Function Logic

### Input:
```json
{
  "numbers": [22, 11, 33, 11, 22]
}
```

### Output:
```json
{
  "sorted": [11, 11, 22, 22, 33]
}
```

---

## 🛠️ Setup & Deployment (Terminal Only)

### Step 1: Clone Repository
```bash
git clone https://github.com/dnpgowda/terraform-aws-lambda-api.git
cd terraform-aws-lambda-api
```

### Step 2: Initialize Terraform
```bash
terraform init
```

### Step 3: Validate Configuration
```bash
terraform validate
```

### Step 4: Plan Infrastructure
```bash
terraform plan
```

### Step 5: Apply (Create Resources)
```bash
terraform apply
```

---

## 🌐 Get API Endpoint

After apply, Terraform outputs:
```
api_endpoint = https://xxxxx.execute-api.ap-south-1.amazonaws.com/prod/sort
```

---

## 🧪 Testing the API

### Using curl
```bash
curl -X POST https://<api-endpoint> \
-H "Content-Type: application/json" \
-d '{"numbers":[22,11,33,11,22]}'
```

---

## 🗄️ DynamoDB Storage

Each request stores:

- request
- response
- timestamp

---

## 🧹 Cleanup (IMPORTANT)

Destroy all resources:
```bash
terraform destroy
```

---

## ✅ Deliverables Covered

✔ Serverless API  
✔ Terraform automation  
✔ DynamoDB integration  
✔ CLI deployment  
✔ Resource cleanup  

---

## 📌 Notes

- Always run `terraform destroy` after testing  
- Use correct AWS profile:
```bash
export AWS_PROFILE=deepdusttaskone
```

---

## 👨‍💻 Author

Pavan


---

## 🔗 GitHub Repository

https://github.com/dnpgowda/terraform-aws-lambda-api
