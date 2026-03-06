import chromadb

client = chromadb.Client()

collection = client.create_collection("research_memory")


def store_memory(text):

    collection.add(
        documents=[text],
        ids=[str(hash(text))]
    )


def retrieve_memory():

    results = collection.get()

    return results["documents"]