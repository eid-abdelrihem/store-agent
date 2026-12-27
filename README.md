# store-agent

A FastAPI backend that answers customer questions from an online store's own policy pages, using RAG (Retrieval-Augmented Generation).

Customers often wait for a support agent to answer something the store has already written down, such as shipping times or return rules. Store Agent is designed to:

- let the store admin upload the policy pages and prepare them for search
- answer customers in Arabic or English, using only those pages
- show the source of every answer
- say when the pages do not cover a question, instead of guessing


## Requirements

- Python 3.12
- Ubuntu (on Windows, use WSL)

## Setup

### 1. Install Miniconda

Download the installer:

```bash
wget https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh
```

Make it executable, then run it:

```bash
chmod +x Miniconda3-latest-Linux-x86_64.sh
./Miniconda3-latest-Linux-x86_64.sh
```

Accept the license, keep the default location, and answer `yes` when asked to initialize conda.

Reload the shell and check that conda works:

```bash
source ~/.bashrc
conda --version
```

### 2. Create the environment

```bash
conda create -n store-app python=3.12
```

Always include the Python version. Without it, conda creates an empty environment with no Python inside.

### 3. Activate the environment

```bash
conda activate store-app
```

Check that Python comes from the right environment:

```bash
which python
python --version
```

The path should contain `envs/store-app`.

### 4. Select the environment in VS Code

1. Install the **WSL** extension and open the project with **WSL: Open Folder in WSL**.
2. Press `Ctrl+Shift+P` and choose **Python: Select Interpreter**.
3. Select `store-app`, then open a new terminal.

### 5. Install the required packages

The app lives in `src/`. From the project root, with `store-app` active:

```bash
cd src
python -m pip install -r requirements.txt
```

### 6. Set up the environment variables

From `src/`:

```bash
cp .env.example .env
```

Then open `.env` and set your own values. Git ignores this file, so never put real keys or passwords in `.env.example`.

## Run the server

From `src/`, with `store-app` active:

```bash
uvicorn main:app --reload --port 5000
```

Open http://localhost:5000/docs to see the endpoints and try them. Press `Ctrl+C` to stop the server.

`--reload` restarts the server when the code changes. Use it only during development.
