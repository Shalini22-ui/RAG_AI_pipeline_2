#used to basically load the documents into the vector databse or we can say chrome db
import os #makes python capable of interacting with document
folder_path = 'data'
def load_documents(folder_path):
    docs = []
    for file in os.listdir(folder_path):
        if file.endswith('.txt'):
             with open(os.path.join(folder_path, file), "r", encoding="utf-8") as f:
                docs.append({
                    "text": f.read(),
                    "source": file
                })

    return docs