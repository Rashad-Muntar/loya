def embed_text(text:str, model):
    embedding = "models/text-embedding-004"
    response = model.content(model=embedding, content=text  )
    return response['embedding']