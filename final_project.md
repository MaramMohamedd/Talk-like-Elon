Objective
Build a small language model that answers questions in the style of Elon Musk. You will build your
own question and answer dataset from his interviews, fine tune an open model with Unsloth, quantize
it to 4 bit GGUF, publish it on Hugging Face, serve it through a FastAPI application that runs in
GitHub Codespaces, and build a user interface that talks to it.
The Goal
Go through the full life cycle of an LLM product: data collection, fine tuning, evaluation, quantization
and deployment. Many decisions are left to you on purpose. Try, compare, and explain your choices in
the report.
Each team has 6 to 8 students. Each team gets a Team ID (example: T07). Split the work between
the members, but every member must be able to explain any part of the project.
1. Dataset
Build your own question and answer dataset from the interview transcripts at elon-musk-interviews.com.
How you collect the transcripts and how you turn them into question and answer pairs is up to you.
• Each pair has a question (the interviewer) and an answer (Elon Musk).
• Clean the data and decide how many pairs you need.
• Keep part of your data aside for your own evaluation (Section 3).
• Save the final dataset in your repository as data/elon_qa.json.
2. Model and Fine Tuning
1. Base model: choose an instruction tuned model with 1B to 4B parameters, for example from the
Unsloth model list.
2. Fine tuning: fine tune it with Unsloth (LoRA) on Google Colab or Kaggle, using the free GPU.
3. Notebook: all your training work goes in notebook.ipynb, submitted with its outputs.
3. Evaluation
Design your own evaluation. Choose how to measure whether the fine tuned model answers better
and more like Elon Musk than the base model, and explain why you chose that method.
• Compare the base model and your fine tuned model on the same held out questions.
• Compare the fine tuned model before and after quantization
4. Quantization and Hugging Face
1. Export your fine tuned model to GGUF with the Q4_K_M quantization.
2. Upload it to a public Hugging Face model repository.
3. The model file never goes into your GitHub repository; your service downloads it from Hugging
Face.
5. FastAPI Service in GitHub Codespaces
Serve your quantized model through a FastAPI application in a public GitHub repository. Opening the
repository in GitHub Codespaces must install everything the service needs; set this up in
.devcontainer/devcontainer.json. Your service must follow this contract exactly.
Program Requirements
1. Validate the request with Pydantic. A request that breaks the rules above returns 422.
2. Load the model once when the app starts, never inside a request.
3. Every question is answered on its own, without conversation history.
4. The service runs on CPU.
5. It starts with one command from the root of your repository:
Submit the link to your public GitHub repository. Only one member submits for the team.
Your repository must have this structure:
<repository>/
notebook.ipynb
report.pdf
requirements.txt
data/
elon_qa.json
app/
main.py
config.py
ui/
.devcontainer/
devcontainer.json
• Submit notebook.ipynb with its outputs. We do not run your training again; the outputs are your
proof.
• Do not put the model file, virtual environments or __pycache__ in the repository.
• Submission Method: submit your Team ID and repository link using the following form.
• Deadline: Tuesday, December 15, 2026.
Important Rules
1. Your GitHub repository and your Hugging Face model must stay public until grading ends.
2. Only the last commit before the deadline is graded. Later commits are ignored.
3. A wrong structure or any missing requirement causes automatic mark deduction.
4. Calling any external AI API, or serving any model other than your own fine tuned model, gives zero
for Section 5.
