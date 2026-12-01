import os

from dotenv import load_dotenv


def replace_openapi():
    load_dotenv()

    with open(os.environ["OPENAPI_FILE_PATH"], "r", encoding="utf-8") as file:
        custom_openapi_schema = yaml.safe_load(file)
    return custom_openapi_schema