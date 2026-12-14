# Smart YouTube Video RAG

Ask a question about a video course and get the exact video number and timestamp where it is covered, plus short notes on the topic.

It works on Hindi-language course videos: Whisper transcribes them and translates them to English, then the transcripts are searched with embeddings and answered by a local LLM. Everything runs locally through Ollama, with no paid API.

## Pipeline

1. **Prepare audio** (`fix_filenames.py`): numbers the course `.mp3` files as `01 - Title.mp3`, `02 - Title.mp3` and so on, so every chunk knows which video it came from.
2. **Transcribe and translate** (`create_chunks.py`): Whisper (`medium`, GPU if available) turns Hindi speech into English text segments with start and end times. The script is restart-safe and skips files it has already done.
3. **Merge segments** (`merge_chunks.py`): joins Whisper's short segments into chunks of about 150 words that end at a sentence boundary, so each chunk carries a complete idea.
4. **Embed** (`read_chunks.py`): embeds every chunk with `bge-m3` through Ollama and saves the vectors to `embeddings.joblib`.
5. **Ask** (`process_incomming.py`): embeds the question, finds the 5 closest chunks by cosine similarity, and has `llama3:8b` answer with the video number and timestamp, followed by key points on the topic.

## Run it

Requirements: Python 3.10+, [Ollama](https://ollama.com), and ffmpeg (needed by Whisper). A GPU is recommended.

```bash
pip install openai-whisper torch pandas numpy scikit-learn joblib requests
ollama pull bge-m3
ollama pull llama3:8b
```

```bash
# put the course .mp3 files in ./audios, then:
python create_chunks.py      # audio -> chunks/
python merge_chunks.py       # chunks/ -> chunks_merged/
python read_chunks.py        # chunks_merged/ -> embeddings.joblib
python process_incomming.py  # ask a question in the terminal
```

## Example

> **Q:** Where does the course explain forwardRef?
>
> **A:** Video 22, around 33:26: a login form reuses one input component for username and password and uses forwardRef to reach its state. *Key points:* ...

## Status

The question-answering pipeline runs from the terminal. `app.py` is the start of a Streamlit interface and is not yet connected to the pipeline.

## Tech stack

Python · OpenAI Whisper · Ollama (bge-m3 embeddings, Llama 3 8B) · scikit-learn · pandas · PyTorch (CUDA)
