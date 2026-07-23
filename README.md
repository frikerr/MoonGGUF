# MoonGGUF

MoonGGUF is a lightweight web interface for interacting with local AI models running through Ollama. It provides a simple browser-based chat interface while all inference is performed on the host machine.

## Features

- Browser-based chat interface
- Automatic detection of installed Ollama models
- Model selection
- Configuration stored in `config.json`
- Lightweight architecture
- Local network access

## Requirements

- Python 3.10 or later
- Ollama

## Installation

Clone the repository:

```bash
git clone https://github.com/frikerr/MoonGGUF.git
cd MoonGGUF
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Install Ollama from:

https://ollama.com

Download a model:

```bash
ollama pull llama3.2
```

Start the model:

```bash
ollama run llama3.2
```

Run MoonGGUF:

```bash
python app.py
```

## Usage

Open the application in your browser:

```
http://localhost:8000
```

To access it from another device on the same network:

```
http://<HOST_IP>:8000
```

All AI inference is performed on the computer running MoonGGUF and Ollama.

## Project Structure

```
MoonGGUF/
├── app.py
├── index.html
├── style.css
├── config.json
├── requirements.txt
└── README.md
```

## Configuration

Application settings are stored in `config.json`.

Example:

```json
{
  "theme": "dark",
  "model": "llama3.2"
}
```

## Technologies

- Python
- Flask
- HTML
- CSS
- JavaScript
- Ollama REST API

## Repository

https://github.com/frikerr/MoonGGUF

## License

This project is licensed under the MIT License.