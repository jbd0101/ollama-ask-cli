# ollama-cli tool

This projects consist of simple cli tool written in python and packaged with docker to interface with an external OLLAMA server. 
I wasn't pleased by the existing projects, and wanted something super simple to install and use. 


## usage 

The goal isn't to replace the web ui, but to give superfast responses when you are in your terminal. 
By default, the script will ask mistral-b7:instruct, as it seems to be the fastest. 
```
alias ask='docker run -e OLLAMA_URL=<url> \
                    -e OLLAMA_AUTH_TOKEN=<token> \
                    -i ghcr.io/jbd0101/ollama-ask-cli:master \
                    python ask.py -m mistral:7b-instruct'

$ git diff | ask "create a short commit message"
 "Updated README with detailed explanation of CLI AI interaction script and TLS information"


$ cat ask.py | ask "explain this code"                   
 This Python script is designed to interact with an AI model (Ollama) through a command-line interface. The main functionality of the code includes:

1. `send_request()`: A function that sends API requests to Ollama's endpoint using provided settings such as URL, token, model, and system prompt. It can handle both chat mode (interactive sessions) and non-chat mode (single response).

2. `start_chat()`: Initializes an interactive chat session with the user. It gathers initial messages from piped input and command line arguments, then enters a loop for continuous interaction with the user until an "exit" or "quit" command is given.

3. `process()`: Takes data (either piped input or command-line arguments), the model to use, and verbose output option as inputs. It sends an API request to Ollama's endpoint with the provided data and model and prints the response.

4. `main()`: Sets up argument parsing using argparse, collects piped input, processes the input based on user-provided settings, and starts a chat session if chat mode is enabled.

In summary, this code serves as a CLI for interacting with an AI model, enabling users to ask questions or engage in conversations while receiving accurate and straightforward responses.



$ ask "explain tls"       
 Transport Layer Security (TLS) is a cryptographic protocol designed to provide secure communication on the internet. TLS encrypts data sent between two systems, such as a web server and a web browser, protecting it from eavesdropping, tampering, or forgery.

TLS uses a combination of symmetric and asymmetric encryption algorithms to ensure that only the intended recipient can read the data. During a TLS handshake, the client (usually a web browser) and server exchange keys and certificates to authenticate each other and establish an encrypted connection. The most recent version of TLS is TLS 1.3, which was released in August 2018 and offers better performance and security over previous versions.

TLS is widely used on the internet for securing web browsing, email, instant messaging, and other applications that require confidentiality and integrity of data transmissions. The use of TLS helps ensure that sensitive information, such as login credentials and financial transactions, are protected from attackers who may be intercepting network traffic.

```

The following environment variables are available
1. `OLLAMA_URL` - Default value: `http://localhost:11434` (The Ollama API endpoint)
2. `OLLAMA_AUTH_TOKEN` - No default value, it can be set or left empty
3. `OLLAMA_SYSTEM_PROMPT` - Default value: `"you are an assistant on a cli, your responses must be correct and straightforward."` (The system prompt for the Ollama model)
