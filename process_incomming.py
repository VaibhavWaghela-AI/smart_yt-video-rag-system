import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import requests
import os,json
import joblib


def create_embedding(text_list):
    r = requests.post("http://localhost:11434/api/embed", json={
        "model": "bge-m3",
        "input": text_list
    })

    embedding = r.json()
    return embedding
def inference(prompt):
    """
    Sends a prompt to the Ollama API and returns only the text response.
    """
    try:
        r = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3:8b", # It's good practice to use the full model tag
                "prompt": prompt,
                "stream": False  # This is the key: tells Ollama to send the full response at once
            },
            timeout=60 # Add a timeout to prevent it from hanging forever
        )
        # Check if the request was successful
        r.raise_for_status()

        # Get the full response dictionary
        response_dict = r.json()

        # Extract and return ONLY the 'response' text
        return response_dict['response']

    except requests.exceptions.RequestException as e:
        print(f"An error occurred with the API request: {e}")
        return None

df=joblib.load("embeddings.joblib")
 
incoming_query= input("Enter your question:")
question_embedding=create_embedding([incoming_query])['embeddings'][0]
# print(question_embedding)
# find similarities of question_embeddings with other embeddings
# This extracts the vector first, then passes a list containing the vector
similarities = cosine_similarity(np.vstack(df['embedding']), [question_embedding]).flatten()
print(similarities)
print(similarities.argsort())
top_results = 5
max_indx = similarities.argsort()[::-1][0:top_results]
# print(max_indx)
new_df = df.loc[max_indx] 

prompt = f'''You are an expert AI assistant for Vaibhav's React course. Your task is to perform two actions based ONLY on the provided video transcript chunks.

First, carefully read the context below to understand the topic.

**Task 1: Answer the User's Question**
Directly answer the user's question about where to find information in the course. Cite the video number and timestamp.

**Task 2: Provide Technical Summary Notes**
After answering the question, create a section titled "Key Points on [User's Topic]". In this section, provide a brief, point-wise summary of the **technical details, use cases, and limitations of the topic** as described in the context. **Ignore any meta-commentary about the course, projects, likes, or comments.**

Present your final response clearly, with the direct answer first, followed by the "Key Points" summary.

### Context:
{new_df[["title", "number", "start", "end", "text"]].to_json(orient="records")}

### Question:
{incoming_query}


'''
with open("prompt.txt", "w") as f:
    f.write(prompt)

response= inference(prompt)
print(response)

with open ("response.txt","w") as f:
    f.write(response)

# for index,item in new_df.iterrows():
#     print(f"\n\n--- Result {index+1} (Score: {similarities[item['chunk_id']]:.4f}) ---")
#     print(f"Title: {item['title']}")
#     print(f"Chunk Number: {item['number']}")
#     print(f"Text: {item['text']}")