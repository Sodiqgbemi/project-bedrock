"""Draw architecture.png for the exam README."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1600, 1000
img = Image.new("RGB", (W, H), "#0f172a")
d = ImageDraw.Draw(img)

try:
    font_title = ImageFont.truetype("arial.ttf", 36)
    font = ImageFont.truetype("arial.ttf", 20)
    font_small = ImageFont.truetype("arial.ttf", 16)
except OSError:
    font_title = font = font_small = ImageFont.load_default()


def box(xy, fill, outline, text, sub=None):
    d.rounded_rectangle(xy, radius=12, fill=fill, outline=outline, width=3)
    x1, y1, x2, y2 = xy
    d.text((x1 + 16, y1 + 12), text, fill="white", font=font)
    if sub:
        d.text((x1 + 16, y1 + 40), sub, fill="#cbd5e1", font=font_small)


d.text((40, 24), "Project Bedrock  |  InnovateMart on Amazon EKS", fill="white", font=font_title)
d.text((40, 72), "Region us-east-1   VPC project-bedrock-vpc  10.0.0.0/16   Tag Project=barakat-2026-capstone", fill="#94a3b8", font=font_small)

box((40, 120, 280, 210), "#1d4ed8", "#93c5fd", "Internet users", "HTTP :80")
box((340, 120, 640, 210), "#0369a1", "#7dd3fc", "GitHub Actions", "OIDC role bedrock-github-actions")
box((700, 120, 980, 210), "#0f766e", "#5eead4", "Amazon ECR", "11 repos project-bedrock/*")
box((1040, 120, 1320, 210), "#7c3aed", "#c4b5fd", "Secrets Manager", "project-bedrock/cart-redis")

d.rounded_rectangle((40, 250, 1560, 960), radius=18, outline="#38bdf8", width=3)
d.text((60, 266), "VPC  project-bedrock-vpc   10.0.0.0/16", fill="#7dd3fc", font=font)

d.rounded_rectangle((70, 310, 760, 620), radius=14, outline="#fbbf24", width=2)
d.text((90, 322), "Public subnets", fill="#fde68a", font=font)
box((90, 360, 400, 450), "#b45309", "#fcd34d", "Public subnet A", "us-east-1a")
box((420, 360, 740, 450), "#b45309", "#fcd34d", "Public subnet B", "us-east-1b")
box((90, 470, 400, 560), "#b45309", "#fcd34d", "ALB", "boutique-ingress")
box((420, 470, 740, 560), "#b45309", "#fcd34d", "NAT gateway", "exactly one + Elastic IP")
box((90, 575, 740, 610), "#92400e", "#fcd34d", "Internet Gateway", None)

d.rounded_rectangle((800, 310, 1530, 920), radius=14, outline="#34d399", width=2)
d.text((820, 322), "Private subnets", fill="#6ee7b7", font=font)
box((820, 360, 1140, 450), "#047857", "#6ee7b7", "Private subnet A", "us-east-1a")
box((1160, 360, 1500, 450), "#047857", "#6ee7b7", "Private subnet B", "us-east-1b")
box((820, 470, 1500, 590), "#047857", "#6ee7b7", "EKS  project-bedrock-cluster  1.37", "node group bedrock-nodes  3 x t3.medium")
box((820, 610, 1500, 740), "#065f46", "#6ee7b7", "Online Boutique pods", "namespace online-boutique   Helm release onlineboutique")
box((820, 760, 1500, 890), "#115e59", "#5eead4", "ElastiCache Redis", "bedrock-cart-redis   cache.t4g.micro")

d.line((280, 165, 340, 165), fill="#93c5fd", width=3)
d.line((245, 470, 245, 250), fill="#fcd34d", width=3)
d.line((245, 250, 160, 210), fill="#93c5fd", width=3)
d.line((580, 515, 820, 530), fill="#fcd34d", width=3)
d.line((1160, 590, 1160, 610), fill="#6ee7b7", width=3)
d.line((1160, 740, 1160, 760), fill="#5eead4", width=3)
d.line((840, 165, 1040, 165), fill="#c4b5fd", width=3)
d.line((490, 210, 490, 250), fill="#93c5fd", width=3)

img.save("architecture.png")
print("wrote architecture.png")
