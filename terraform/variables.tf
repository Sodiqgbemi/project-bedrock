variable "use_emulator" {
  type        = bool
  description = "When true, send AWS API calls to the local AWS Emulator."
  default     = false
}

variable "region" {
  type        = string
  description = "AWS region for every resource."
  default     = "us-east-1"
}

variable "student_id" {
  type        = string
  description = "Student ID using letters and digits only."
  default     = "altsoebar0260158"
}

variable "budget_email" {
  type        = string
  description = "Email that receives the 80 percent budget alert."
  default     = "sodiqgbemishola4@gmail.com"
}

variable "github_org" {
  type    = string
  default = "Sodiqgbemi"
}

variable "github_repo" {
  type        = string
  description = "GitHub repository name trusted by the OIDC role."
  default     = "project-bedrock"
}
