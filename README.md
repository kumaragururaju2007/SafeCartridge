# SafeCartridge: A Wearable-Bound, Hardware-Secured Encrypted Knowledge Cartridge Framework for Offline Retrieval-Augmented Generation

## Problem Statement
Technicians, maintenance engineers and plant workers often need quick answers from confidential documents such as equipment manuals, safety procedures and design files. AI assistants based on Retrieval-Augmented Generation (RAG) can give these answers, but today's options have serious gaps. Cloud-based assistants send private documents to outside servers and stop working without internet. Ordinary offline assistants keep the documents in readable form, so a stolen laptop, a copied drive or one hacked software account exposes everything. Access rules written only in software can be bypassed, anyone can collect a whole document set by simply asking many questions, a person forced to unlock the system has no way to signal danger, and most offline tools cannot tell who asked what. Organizations that handle sensitive technical knowledge therefore have to choose between convenience and security.

## Description
SafeCartridge is an offline secure RAG assistant that makes security a property of the hardware, not only of the application code. The organization's knowledge is stored in encrypted form on a plug-in USB cartridge. It can be unlocked only when three things are present together: the authorized device, the cartridge itself, and a wearable (smartwatch or band) worn by an authorized user. A copied cartridge is useless without the other two.

A user first taps an RFID/NFC card, and the system checks the user database to allow or block the session and to apply that user's query limit. While the wearable stays on the wearer and in range, it keeps the session alive. The unlocked knowledge exists only in the device's memory, never on disk in readable form, and it is wiped as soon as the wearable is removed or leaves range. Questions are answered by a small language model running locally on a Raspberry Pi, and every answer shows the source it came from. Extra protections watch for scraping, physical tampering and forced unlocking, and every event is written to a tamper-evident log tagged with the user.

## Key Features
- Fully offline RAG: documents are searched and answered locally on the device, with each answer showing its source
- Encrypted USB cartridge: knowledge is unreadable without the matching device and wearable, so copying the cartridge gives nothing
- Wearable-bound access: a live check from the worn wearable keeps the session open, and removing it locks the system and wipes decrypted data from memory
- RFID/NFC user identity: unknown or blocked cards are rejected, and each allowed user gets a personal query limit
- Decoy chunks: fake but plausible entries in the search index raise an alert, and repeated hits lock the session, when someone tries to scrape the knowledge
- Hardware query budget: a hardware counter limits how many questions a cartridge can answer, so bulk extraction by repeated questioning is slowed down
- Tamper sensors: opening the case is detected, the session is locked and the event is logged
- Duress mode and audit log: a secret gesture switches to harmless answers while silently alerting, and all activity is kept in a hash-chained log that shows any edits

## Technologies Used
- Language: Python 3
- Language model: Qwen2.5 1.5B Instruct (quantized, GGUF) run with llama.cpp through llama-cpp-python
- Embeddings: sentence-transformers (BAAI/bge-small-en-v1.5)
- Vector search: FAISS
- PDF reading: pypdf
- Cryptography: Python `cryptography` library (AES-GCM, HMAC, HKDF)
- Database and logging: SQLite
- Hardware: Raspberry Pi, secure element chip, Bluetooth Low Energy wearable, RFID/NFC reader and cards, tamper switch and light sensor

## Tools Used
- Visual Studio Code
- Python virtual environment (venv) and pip
- Git and GitHub
- Python test scripts for retrieval and answer evaluation

## Team Members
| Name | Roll Number | Role |
|---|---|---|
| Kumara Guru R | 7376251CS267 | Team lead, RAG pipeline and system integration |
| Hari Priya C | 7376252IT173 | Cryptography and key handling |
| Jeevitha N | 7376252AL144 | Wearable and Bluetooth heartbeat |
| Sheerinbanu N | 7376252AL215 | RFID/NFC identity and user database |
| Girijaa K | 7376252IT159 | Decoys, query budget, tamper sensors, duress mode and audit log |
| Nanda Kishore S R | 7376251CS306 | Hardware assembly, testing and documentation |

## How to Run
The working prototype is the offline RAG pipeline. Steps for the encrypted cartridge and the hardware are to be added.

1. Clone the repository:
   ```
   git clone https://github.com/<your-account>/<repository-name>.git
   cd <repository-name>
   ```
2. Create and activate a virtual environment (use Python 3.10 to 3.12):
   ```
   python -m venv venv
   venv\Scripts\activate          # Windows
   source venv/bin/activate       # Linux / macOS
   ```
3. Install the libraries:
   ```
   pip install llama-cpp-python faiss-cpu sentence-transformers cryptography pypdf
   ```
4. Download `qwen2.5-1.5b-instruct-q4_k_m.gguf` from the Hugging Face repository `Qwen/Qwen2.5-1.5B-Instruct-GGUF` and place it in a folder named `models`.
5. Put one or more text-based PDF files in a folder named `docs`.
6. Run the assistant from the project root:
   ```
   python builder/rag_basic.py
   ```
7. Type a question about your PDFs. The answer and its source pages are printed. Press Enter on a blank line to quit.

The embedding model is downloaded on the first run, and the system works offline after that.
