def chunk(text , chunk_size=100 , overlap=20):
    start = 0
    chunks = []
    while (start < len(text)):
        end = start + chunk_size
        chunks.append(text[start:end])
        start = end - overlap 
        return chunks
