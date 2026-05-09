
# IVR README

<div align="center">

# AI-Powered IVR System

```text id="9rj13k"
Streaming Telephony • Real-Time Voice AI • Async Audio Pipelines • Tenant-Aware Retrieval
```

Real-time conversational IVR platform engineered around:

* Twilio WebSocket audio streaming
* live speech recognition
* streaming LLM inference
* async voice synthesis
* tenant-aware context retrieval

</div>

---

# System Architecture

```text id="b4u7ek"
Twilio audio stream
        ↓
audio decoding
        ↓
speech recognition
        ↓
context retrieval
        ↓
LLM streaming inference
        ↓
TTS synthesis
        ↓
audio response
```

---

# Core Systems

## Real-Time Telephony Pipeline

Streaming telephony backend supporting:

* Twilio WebSocket audio
* µ-law audio decoding
* PCM resampling
* real-time transcription
* async audio streaming

```text id="b5xlrx"
Twilio stream
      ↓
audio decoding
      ↓
PCM conversion
      ↓
speech recognition
      ↓
live transcript
```

**Core files**

* `main.py`
* `audio_stream.py`

---

## Multi-Tenant Call Sessions

Isolated async session architecture supporting:

* concurrent call handling
* per-call memory
* isolated recognizers
* independent TTS pipelines
* interruption-safe workflows

```text id="6k3o07"
incoming call
      ↓
session creation
      ↓
isolated state
      ↓
conversation lifecycle
      ↓
session cleanup
```

**Core files**

* `call_session.py`

---

## Streaming LLM Engine

Real-time conversational inference layer with:

* Gemini SSE streaming
* partial response emission
* filler injection
* interruption cancellation
* streaming response handling

```text id="1r6hyh"
user speech
      ↓
LLM streaming
      ↓
sentence parsing
      ↓
voice synthesis
      ↓
live playback
```

**Core files**

* `llm_engine.py`

---

## Tenant-Aware Retrieval Layer

Dynamic retrieval engine supporting:

* FAQ matching
* service retrieval
* pricing lookup
* grounded prompt generation
* structured tenant configs

```text id="6qusj8"
user query
     ↓
intent matching
     ↓
tenant retrieval
     ↓
prompt assembly
     ↓
LLM response
```

**Core files**

* `retrieval_engine.py`
* `tenant_loader.py`

---

# Features

* Real-time telephony AI
* WebSocket voice streaming
* Live speech recognition
* Streaming LLM responses
* Async TTS synthesis
* Multi-tenant architecture
* Tenant-aware retrieval
* Dockerized deployment

---

# Stack

<div align="center">

![Python](https://img.shields.io/badge/Python-0d1117?style=for-the-badge\&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0d1117?style=for-the-badge\&logo=fastapi)
![Docker](https://img.shields.io/badge/Docker-0d1117?style=for-the-badge\&logo=docker)
![WebSocket](https://img.shields.io/badge/WebSocket-0d1117?style=for-the-badge)
![Twilio](https://img.shields.io/badge/Twilio-0d1117?style=for-the-badge\&logo=twilio)
![Gemini](https://img.shields.io/badge/Gemini-0d1117?style=for-the-badge)

</div>

---

# Running

```bash
pip install -r requirements.txt
python main.py
```
