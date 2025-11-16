#!/usr/bin/env python3
import sys
import argparse
import fileinput
import requests
import os

def send_request(prompt, model, url, token, system, isChat=False) -> str:
    endpoint = ""
    if isChat:
        endpoint = f"{url.rstrip('/')}/api/chat" 
        payload = {
            "model": model,
            "messages": prompt,
            "stream": False,
            "system": system
        }
    else:
        endpoint = f"{url.rstrip('/')}/api/generate" 
        payload = {
            "model": model,
            "prompt": prompt,
            "stream": False,
            "system": system
        }


    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"


    try:
        resp = requests.post(endpoint, headers=headers, json=payload, timeout=30)
        resp.raise_for_status()
    except requests.RequestException as exc:
        raise RuntimeError(f"HTTP request to {endpoint} failed: {exc}") from exc

    try:
        data = resp.json()
    except ValueError as exc:
        raise RuntimeError(f"Non‑JSON response from {endpoint}: {resp.text}") from exc

    # Ollama returns `message.content` in the reply
    try:
        if isChat:
            return data["message"]["content"]
        return data["response"]
    except (KeyError, TypeError) as exc:
        raise RuntimeError(f"Unexpected response format: {data}") from exc

def start_chat(piped_input, cmd_args, model, verbose):
    """Start an interactive chat session with Ollama."""
    # Gather all initial messages – piped data first, then command‑line args
    messages = list(piped_input)
    if cmd_args:
        messages.extend(cmd_args)

    # Environment / connection settings
    url = os.getenv("OLLAMA_URL", "http://localhost:11434")
    token = os.getenv("OLLAMA_AUTH_TOKEN")
    system = os.getenv("OLLAMA_SYSTEM_PROMPT",
                       "you are an assistant on a cli, your responses must be correct and straightforward.")

    # Conversation history: list of tuples (role, content)
    # role is either "user" or "assistant"
    history = []
    # Main chat loop
    while True:
        try:
            user_input = input(">>> ").strip()
        except EOFError:
            # Ctrl‑D or other EOF: exit gracefully
            print("\n[Chat] Exiting.")
            break

        if user_input.lower() in {"exit", "quit"}:
            print("[Chat] Exiting.")
            break

        # Append user turn
        history.append({"role": "user", "content": user_input})
        if verbose:
            sys.stderr.write(f"[DEBUG] Sending prompt with {len(history)} turns\n")

        try:
            reply = send_request(history, model, url, token, system,True)
        except RuntimeError as exc:
            sys.stderr.write(f"ERROR: {exc}\n")
            break

        # Append assistant turn and display
        history.append({"role": "assistant", "content": reply})
        print(reply)


def process(data, prompt,model,verbose):
    url = os.getenv("OLLAMA_URL", "http://localhost:11434")
    token = os.getenv("OLLAMA_AUTH_TOKEN")  # None if not set
    system = os.getenv("OLLAMA_SYSTEM_PROMPT","you are an assistant on a cli, your responses must be correct and straightforward.")
    prompt =  " ".join(prompt)
    prompt = str(data) + prompt
    if verbose:
        sys.stderr.write(f"[DEBUG] Using Ollama endpoint: {url}\n")
        if token:
            sys.stderr.write("[DEBUG] Using bearer token\n")
        else:
            sys.stderr.write("[DEBUG] No token supplied\n")
        sys.stderr.write(f"[DEBUG] Prompt ({len(prompt)} chars): {prompt!r}\n")

    try:
        reply = send_request(prompt, model, url, token,system)
    except RuntimeError as exc:
        sys.stderr.write(f"ERROR: {exc}\n")
        sys.exit(1)

    # Print the plain reply (no JSON wrapper)
    print(reply)


def main():
    # Set up argument parser
    parser = argparse.ArgumentParser(description='Process piped input and command-line arguments')
    parser.add_argument('args', nargs='*', help='Additional arguments')
    parser.add_argument('-m', '--model', help='Processing model',default="mistral:7b-instruct")
    parser.add_argument('-c', '--chat', help='Processing model',action="store_true")
    parser.add_argument('-v', '--verbose', action='store_true', help='Verbose output')
    
    # Parse command line arguments
    args = parser.parse_args()
    
    # Collect piped input
    piped_input = []
    try:
        # Check if there's piped input
        if not sys.stdin.isatty():
            # Read all lines from stdin
            piped_input = [line.rstrip('\n') for line in sys.stdin]
        else:
            # No piped input, use command line arguments
            if args.args:
                piped_input = args.args
    except Exception as e:
        print(f"Error reading input: {e}", file=sys.stderr)
        sys.exit(1)
    
    # Process the input
    if args.verbose:
        print(f"Arguments: {args.args}")
        print(f"Mode: {args.model}")
        print(f"Piped input: {piped_input}")

    if args.chat:
        start_chat(piped_input,args.args,args.model,args.verbose)
        return
    
    process(piped_input,args.args,args.model,args.verbose)

if __name__ == '__main__':
    main()
