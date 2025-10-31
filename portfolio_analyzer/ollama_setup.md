# Setting up Ollama and a Local LLM

This guide will walk you through setting up Ollama and a local Large Language Model (LLM) for the portfolio analyzer.

## 1. Install Ollama

First, you need to install Ollama on your system. Follow the instructions for your operating system on the [Ollama website](https://ollama.ai/).

**For Linux:**
```bash
curl -fsSL https://ollama.com/install.sh | sh
```

**For macOS and Windows:**
Download the appropriate installer from the [Ollama website](https://ollama.ai/).

## 2. Download a Local LLM

Once Ollama is installed, you need to download a local LLM. We recommend using a model that is good at summarization and analysis. Here are a few suggestions:

*   **`mistral`**: A good general-purpose model.
*   **`llama2`**: Another popular and powerful model.
*   **`gemma`**: A new model from Google.

To download a model, open your terminal and run the following command (replace `mistral` with your chosen model):

```bash
ollama run mistral
```

This will download the model and start the Ollama server.

## 3. Using the `ollama` Python Library

The `ollama` Python library allows you to interact with the local LLM from your Python code. Here's a simple example of how to use it:

```python
import ollama

def analyze_text(text):
    """
    Analyzes the given text using a local LLM.

    Args:
        text (str): The text to analyze.

    Returns:
        str: The analysis from the LLM.
    """
    response = ollama.chat(model='mistral', messages=[
      {
        'role': 'user',
        'content': f'Analyze the following text and provide a summary:\n\n{text}',
      },
    ])
    return response['message']['content']

if __name__ == '__main__':
    sample_text = "This is a sample text for analysis."
    analysis = analyze_text(sample_text)
    print(analysis)
```

You can run this script to test your Ollama setup. Make sure the Ollama server is running before you execute the script.
