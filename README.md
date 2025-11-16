# ollama-cli tool

This projects consist of simple cli tool written in python and packaged with docker to interface with an external OLLAMA server. 
I wasn't pleased by the existing projects, and wanted something super simple to install and use. 


## usage 

The goal isn't to replace the web ui, but to give superfast responses when you are in your terminal. 
By default, the script will ask mistral-b7:instruct, as it seems to be the fastest. 
```
alias ask=docker run -e OLLAMA_URL=https://<address>:<port> -e OLLAMA_AUTH_TOKEN=<auth token> <the repo>:latest python ask.py 
```

