import boto3
import uuid
from app.config import ACCESS_KEY, SECRET_ACCESS_KEY, REGION, BUCKET

s3 = boto3.client(
    "s3",
    aws_access_key_id=ACCESS_KEY,
    aws_secret_access_key=SECRET_ACCESS_KEY,
    region_name=REGION
)

def upload_image(file):
    file_extension = file.filename.split(".")[-1]
    unique_name = f"{uuid.uuid4()}.{file_extension}"

    s3.upload_fileobj(
        file.file,
        BUCKET,
        unique_name,
        ExtraArgs={
            "ContentType": file.content_type
        }
    )

    url = f"https://{BUCKET}.s3.{REGION}.amazonaws.com/{unique_name}"
    return url