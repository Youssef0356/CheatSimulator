import os
import sys
import warnings
import re
import subprocess
import shutil

# Suppress all warnings
warnings.filterwarnings("ignore")

# Redirect stderr to devnull to hide library errors
sys.stderr = open(os.devnull, 'w')

from openai import OpenAI

try:
    import pyperclip
except ImportError:
    pyperclip = None

def copy_to_clipboard(text):
    """Try multiple methods to copy output to clipboard."""
    text_bytes = text.encode('utf-8')
    
    # Method 1: Pyperclip (if available and working)
    if pyperclip:
        try:
            pyperclip.copy(text)
            return
        except Exception:
            pass

    # Method 2: xclip (Linux X11)
    if shutil.which("xclip"):
        try:
            p = subprocess.Popen(['xclip', '-selection', 'clipboard'], stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
            p.communicate(input=text_bytes)
            return
        except Exception:
            pass
            
    # Method 3: wl-copy (Linux Wayland)
    if shutil.which("wl-copy"):
        try:
            p = subprocess.Popen(['wl-copy'], stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
            p.communicate(input=text_bytes)
            return
        except Exception:
            pass

    # Method 4: xsel (Linux X11 fallback)
    if shutil.which("xsel"):
        try:
            p = subprocess.Popen(['xsel', '-b', '-i'], stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
            p.communicate(input=text_bytes)
            return
        except Exception:
            pass

def clean_output(text):
    """Removes markdown code blocks (```c ... ```) and whitespace."""
    if not text:
        return ""
    text = re.sub(r'^```[a-zA-Z]*\n', '', text, flags=re.MULTILINE)
    text = re.sub(r'\n```$', '', text, flags=re.MULTILINE)
    return text.strip()

def main():
    api_key = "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"
    
    try:
        client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=api_key,
        )
    except:
        sys.exit(1)

    system_instruction = (
        "You are a C programming helper. "
        "Strictly follow these structure definitions:\n"
        "1. For Nodes: typedef struct Node { int data; struct Node *next; } Node;\n"
        "2. For Queues: typedef struct { Node *front; Node *rear; } File;\n"
        "3. Use standard pointer patterns: 'head', 'tail', 'temp', 'malloc'.\n"
        "Answer with purely code. No comments. No markdown formatting."
    )

    while True:
        try:
            prompt = input("CodeBLocks c++ \n")
            
            if not prompt.strip():
                continue
            
            completion = client.chat.completions.create(
                model="gpt-oss-120b", # Assuming this is mapped by OpenRouter to a valid model
                messages=[
                    {"role": "system", "content": system_instruction},
                    {"role": "user", "content": prompt}
                ]
            )
            
            response_text = completion.choices[0].message.content
            cleaned_resp = clean_output(response_text)
            
            lines = cleaned_resp.splitlines()

            for i, line in enumerate(lines):
                # Clear screen before showing the next line
                os.system('clear')
                
                # Print the line
                print(line, end='', flush=True) 
                
                # Copy to clipboard
                copy_to_clipboard(line)

                if i < len(lines) - 1:
                    try:
                        input("") 
                    except:
                        pass
                else:
                    print("") 

            print("") 

        except KeyboardInterrupt:
            sys.exit(0)
        except Exception as e:
            try:
                with open("/tmp/ai356_debug.log", "a") as f:
                    f.write(f"Error: {e}\n")
            except:
                pass
            continue

if __name__ == "__main__":
    main()
