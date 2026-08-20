import whisper
import json

model=whisper.load_model("large-v2")
result=model.transcribe(audio="audios/output_clip.mp3", language="hi", task="translate")
print(result["segments"]) 
chunks=[]
for segment in result["segments"]:
    chunks.append(f"start : {segment["start"]}  end : {segment["end"]}  text : {segment["text"]}" )
    print(chunks)
with open("chunks.json","w")as f:
    json.dump(chunks,f)