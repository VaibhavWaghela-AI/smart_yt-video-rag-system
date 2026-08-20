import requests
import os,json
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import joblib

def create_embedding(text_list):
    r = requests.post("http://localhost:11434/api/embed", json={
        "model": "bge-m3",
        "input": text_list
    })

    embedding = r.json()
    return embedding


# a = create_embedding("Cat sat on the mat")
# print(a)

jsons=os.listdir("chunks_merged")
my_dicts=[]
chunk_id=0
for json_file in jsons:
    with open(f"chunks_merged/{json_file}") as f:
        content= json.load(f)
        print(f"Processing {json_file} with {len(content)} chunks")
        embeddings=create_embedding([c['text'] for c in content])
    for i,chunk in enumerate(content):
        # print(chunk)
        chunk['chunk_id']=chunk_id
        chunk['embedding'] = embeddings['embeddings'][i]
        chunk_id+=1
        my_dicts.append(chunk)

        
# print(my_dicts)
df=pd.DataFrame.from_records(my_dicts)
# print(df)
# print(df.columns.tolist())
joblib.dump(df,"embeddings.joblib")