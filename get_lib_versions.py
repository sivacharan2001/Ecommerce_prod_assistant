import importlib.metadata
packages = ['langchain', 'langchain-core', 'python-dotenv']

for pck in packages:
    try:
        version = importlib.metadata.version(pck)
        print(f"{pck}== {version}")
    except importlib.metadata.PackageNotFoundError:
        print(f"{pck} is not installed.")