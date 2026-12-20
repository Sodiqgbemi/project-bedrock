# Project Bedrock

InnovateMart Online Boutique on Amazon EKS for the Barakat 2026 third-semester exam.

## Architecture

![Project Bedrock architecture](architecture.png)

Internet traffic reaches an Application Load Balancer in the public subnets. The ALB forwards requests to the `frontend` service in the `online-boutique` namespace. The 11 shop services run on EKS worker nodes in private subnets. The cart service stores data in ElastiCache Redis, also in the private subnets. Container images live in Amazon ECR. GitHub Actions assumes `bedrock-github-actions` through OIDC and deploys without stored AWS keys.

## Prerequisites

- AWS account, region `us-east-1`
- Terraform 1.11 or later
- AWS CLI v2, kubectl, Helm 3 or later, Git, Docker, jq
- Student ID used in names: `altsoebar0260158`
- State bucket `bedrock-tfstate-altsoebar0260158`

## Rehearsal on the AWS Emulator

The AWS Emulator is a local fake AWS. It costs nothing and checks that Terraform is valid before we spend money.

On Windows, build and start it with Docker:

```powershell
docker build -t aws-emulator .
docker run --rm -d --name aws-emulator --memory=2g -p 127.0.0.1:9297:9297 `
  -e HOME="$env:USERPROFILE" -v "$env:USERPROFILE\.aws\emulator:$env:USERPROFILE/.aws/emulator" `
  aws-emulator -p 9297 --telemetry off
```

Point the shell at the emulator, then apply twice:

```powershell
Remove-Item Env:AWS_ACCESS_KEY_ID,Env:AWS_SECRET_ACCESS_KEY,Env:AWS_SESSION_TOKEN,Env:AWS_PROFILE -ErrorAction SilentlyContinue
$env:AWS_ENDPOINT_URL = "https://127.0.0.1:9297"
$env:AWS_SHARED_CREDENTIALS_FILE = "$env:USERPROFILE\.aws\emulator\9297\emulator_credentials"
$env:AWS_CONFIG_FILE = "$env:USERPROFILE\.aws\emulator\9297\config"
$env:AWS_CA_BUNDLE = "$env:USERPROFILE\.aws\emulator\9297\ca.pem"
$env:AWS_REGION = "us-east-1"
$env:AWS_EC2_METADATA_DISABLED = "true"
$env:AWS_DISABLE_HOST_PREFIX_INJECTION = "true"
aws sts get-caller-identity
```

Create `terraform/emulator_override.tf` with a local backend, then:

```powershell
cd terraform
$env:TF_DATA_DIR = ".terraform-emulator"
terraform init
terraform apply -auto-approve -var-file=emulator.tfvars -no-color | Tee-Object ..\evidence\emulator-apply.txt
terraform plan -var-file=emulator.tfvars -no-color | Tee-Object ..\evidence\emulator-replan.txt
```

`emulator-apply.txt` must end with `Apply complete!`. `emulator-replan.txt` must contain `No changes.`

## Deploy

1. Create the state bucket by hand with versioning and Block Public Access.
2. From `terraform/`, run `terraform init` and `terraform apply`.
3. Run `aws eks update-kubeconfig --name project-bedrock-cluster --region us-east-1`.
4. Build and push the 11 images for `linux/amd64`, tagged with the full Git commit SHA.
5. Install the AWS Load Balancer Controller, then deploy the shop with the Helm command in the exam brief.
6. Apply `k8s/ingress.yaml` and open the ALB URL.

## Pipeline

`.github/workflows/terraform.yml` plans Terraform on pull requests and applies on `main` after approval of the `production` environment.

`.github/workflows/deploy.yml` builds all 11 images, deploys Helm release `onlineboutique`, applies the Ingress, and fails unless `/_healthz` returns 200.

Both workflows use GitHub OIDC and the role `bedrock-github-actions`. No AWS access keys are stored in GitHub.

## Teardown

Do these steps in this order. Skipping step 1 leaves the ALB and its security groups behind, and they block VPC deletion.

1. `kubectl delete -f k8s/ingress.yaml`, then wait until the ALB is gone from the EC2 console.
2. `helm uninstall kps -n monitoring`, `helm uninstall onlineboutique -n online-boutique` and `helm uninstall aws-load-balancer-controller -n kube-system`.
3. `terraform destroy`.
4. Delete the access key of `bedrock-dev-view` if Terraform did not, then empty and delete the state bucket.

Do steps 1 to 3 at the end of every work session. Do all four only after the grade is published.
