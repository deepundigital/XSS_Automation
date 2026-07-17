from config.settings import settings
from config.config_loader import load_yaml

print(settings.APP_NAME)
print(settings.APP_VERSION)

scanner = load_yaml("scanner.yaml")
print(scanner)

payloads = load_yaml("payloads.yaml")
print(payloads)