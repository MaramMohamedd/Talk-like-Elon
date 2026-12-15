HF_REPO_ID = "Ola-Mansour/elon-qwen3-4b-gguf"
GGUF_FILENAME = "elon-qwen3-4b.Q4_K_M.gguf"
BASE_MODEL = "unsloth/Qwen3-4B-Instruct-2507"
QUANTIZATION = "Q4_K_M"

# Must stay exactly like this: it is the prompt used in training.
SYSTEM_PROMPT = ("You are Elon Musk answering a question in an interview. "
                 "Answer in the first person, in his speaking style, in a short paragraph.")

# Decoding choices (not part of the API contract)
REPEAT_PENALTY = 1.1      # try 1.15 if answers still loop
REPEAT_LAST_N = 128
N_CTX = 1024