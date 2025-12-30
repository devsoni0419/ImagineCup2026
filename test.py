import os
from dotenv import load_dotenv

load_dotenv()

print("---- ENVIRONMENT CHECK ----")
print("AZURE_SPEECH_KEY:", "OK" if os.getenv("AZURE_SPEECH_KEY") else "MISSING")
print("AZURE_SPEECH_REGION:", os.getenv("AZURE_SPEECH_REGION"))
print("AZURE_STORAGE_CONNECTION_STRING:", "OK" if os.getenv("AZURE_STORAGE_CONNECTION_STRING") else "MISSING")
print("AZURE_OPENAI_KEY:", "OK" if os.getenv("AZURE_OPENAI_KEY") else "MISSING")
print("AZURE_OPENAI_ENDPOINT:", os.getenv("AZURE_OPENAI_ENDPOINT"))
print()

print("---- AZURE SPEECH TEST ----")
try:
    import azure.cognitiveservices.speech as speechsdk

    speech_config = speechsdk.SpeechConfig(
        subscription=os.environ["AZURE_SPEECH_KEY"],
        region=os.environ["AZURE_SPEECH_REGION"]
    )
    print("Speech service: OK")
except Exception as e:
    print("Speech service: FAILED", e)

print()

print("---- AZURE BLOB STORAGE TEST ----")
try:
    from azure.storage.blob import BlobServiceClient

    blob_service_client = BlobServiceClient.from_connection_string(
        os.environ["AZURE_STORAGE_CONNECTION_STRING"]
    )
    containers = list(blob_service_client.list_containers())
    print("Blob Storage: OK (containers:", len(containers), ")")
except Exception as e:
    print("Blob Storage: FAILED", e)

print()

print("---- AZURE OPENAI TEST ----")
try:
    from openai import AzureOpenAI

    client = AzureOpenAI(
        api_key=os.environ["AZURE_OPENAI_KEY"],
        azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
        api_version="2024-02-01"
    )
    print("Azure OpenAI: OK (client initialized)")
except Exception as e:
    print("Azure OpenAI: FAILED", e)

print("\n---- TEST COMPLETE ----")
