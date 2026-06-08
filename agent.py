import openai
import subprocess
import sys
import os
from config import *
from duckduckgo_search import DDGS

class CodingAssistant:
    def __init__(self):
        openai.api_key = OPENAI_API_KEY
        self.conversation_history = []
        
    def chat(self, message: str) -> str:
        """Main chat interface with manual tool calling"""
        try:
            # Check for tool requests
            message_lower = message.lower()
            
            if "execute code" in message_lower or "run python" in message_lower:
                # Extract code from message
                code = self.extract_code(message)
                if code:
                    result = self.execute_code(code)
                    return f"Code execution result:\n{result}"
            
            elif "search" in message_lower or "web search" in message_lower:
                # Extract search query
                query = self.extract_search_query(message)
                if query:
                    result = self.web_search(query)
                    return f"Search results:\n{result}"
            
            elif "read file" in message_lower:
                # Extract file path
                filepath = self.extract_filepath(message)
                if filepath:
                    result = self.read_file(filepath)
                    return f"File contents:\n{result}"
            
            elif "write file" in message_lower or "save file" in message_lower:
                # Extract file path and content
                file_info = self.extract_file_write(message)
                if file_info:
                    result = self.write_file(file_info)
                    return result
            
            elif "run command" in message_lower or "terminal" in message_lower:
                # Extract command
                command = self.extract_command(message)
                if command:
                    result = self.run_terminal(command)
                    return f"Command result:\n{result}"
            
            # Default to OpenAI conversation
            self.conversation_history.append({"role": "user", "content": message})
            
            response = openai.ChatCompletion.create(
                model=MODEL_NAME,
                messages=self.conversation_history,
                temperature=TEMPERATURE,
                max_tokens=MAX_TOKENS
            )
            
            assistant_message = response.choices[0].message.content
            self.conversation_history.append({"role": "assistant", "content": assistant_message})
            
            return assistant_message
            
        except Exception as e:
            return f"Sorry, I encountered an error: {str(e)}"
    
    def execute_code(self, code: str) -> str:
        """Execute Python code and return output"""
        try:
            result = subprocess.run(
                [sys.executable, '-c', code],
                capture_output=True,
                text=True,
                timeout=30
            )
            return f"Output: {result.stdout}\nError: {result.stderr}"
        except Exception as e:
            return f"Error executing code: {str(e)}"
    
    def web_search(self, query: str) -> str:
        """Search the web using DuckDuckGo"""
        try:
            with DDGS() as ddgs:
                results = list(ddgs.text(query, max_results=5))
            return "\n".join([f"{r['title']}: {r['body']}" for r in results])
        except Exception as e:
            return f"Search error: {str(e)}"
    
    def read_file(self, filepath: str) -> str:
        """Read file contents"""
        try:
            with open(filepath, 'r') as f:
                return f.read()
        except Exception as e:
            return f"Error reading file: {str(e)}"
    
    def write_file(self, input_str: str) -> str:
        """Write to file. Input format: 'filepath: content'"""
        try:
            filepath, content = input_str.split(':', 1)
            filepath = filepath.strip()
            content = content.strip()
            with open(filepath, 'w') as f:
                f.write(content)
            return f"Successfully wrote to {filepath}"
        except Exception as e:
            return f"Error writing file: {str(e)}"
    
    def run_terminal(self, command: str) -> str:
        """Run terminal command"""
        try:
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                timeout=30
            )
            return f"Output: {result.stdout}\nError: {result.stderr}"
        except Exception as e:
            return f"Error running command: {str(e)}"
    
    def chat(self, message: str) -> str:
        """Main chat interface with manual tool calling"""
        try:
            # Check for tool requests
            message_lower = message.lower()
            
            if "execute code" in message_lower or "run python" in message_lower:
                # Extract code from message
                code = self.extract_code(message)
                if code:
                    result = self.execute_code(code)
                    return f"Code execution result:\n{result}"
            
            elif "search" in message_lower or "web search" in message_lower:
                # Extract search query
                query = self.extract_search_query(message)
                if query:
                    result = self.web_search(query)
                    return f"Search results:\n{result}"
            
            elif "read file" in message_lower:
                # Extract file path
                filepath = self.extract_filepath(message)
                if filepath:
                    result = self.read_file(filepath)
                    return f"File contents:\n{result}"
            
            elif "write file" in message_lower or "save file" in message_lower:
                # Extract file path and content
                file_info = self.extract_file_write(message)
                if file_info:
                    result = self.write_file(file_info)
                    return result
            
            elif "run command" in message_lower or "terminal" in message_lower:
                # Extract command
                command = self.extract_command(message)
                if command:
                    result = self.run_terminal(command)
                    return f"Command result:\n{result}"
            
            # Default to conversation
            response = self.conversation.predict(input=message)
            return response
            
        except Exception as e:
            return f"Sorry, I encountered an error: {str(e)}"
    
    def extract_code(self, message: str) -> str:
        """Extract code from message"""
        # Simple extraction - look for code blocks or after keywords
        if "```python" in message:
            start = message.find("```python") + 9
            end = message.find("```", start)
            if end > start:
                return message[start:end].strip()
        elif "```" in message:
            start = message.find("```") + 3
            end = message.find("```", start)
            if end > start:
                return message[start:end].strip()
        # Look for code after "execute" or "run"
        for keyword in ["execute", "run"]:
            if keyword in message.lower():
                parts = message.lower().split(keyword, 1)
                if len(parts) > 1:
                    code = parts[1].strip()
                    if code.startswith(":"):
                        code = code[1:].strip()
                    return code
        return ""
    
    def extract_search_query(self, message: str) -> str:
        """Extract search query"""
        for keyword in ["search for", "search", "find"]:
            if keyword in message.lower():
                parts = message.lower().split(keyword, 1)
                if len(parts) > 1:
                    query = parts[1].strip()
                    return query
        return message  # fallback to whole message
    
    def extract_filepath(self, message: str) -> str:
        """Extract file path"""
        # Look for quoted strings or after "file"
        import re
        quotes = re.findall(r'"([^"]*)"', message)
        if quotes:
            return quotes[0]
        for keyword in ["file", "path"]:
            if keyword in message.lower():
                parts = message.lower().split(keyword, 1)
                if len(parts) > 1:
                    path = parts[1].strip()
                    return path.split()[0]  # take first word
        return ""
    
    def extract_file_write(self, message: str) -> str:
        """Extract file path and content for writing"""
        # Look for "filepath: content" format
        if ":" in message:
            return message.split(":", 1)[1].strip()
        return ""
    
    def extract_command(self, message: str) -> str:
        """Extract terminal command"""
        for keyword in ["run", "execute", "command"]:
            if keyword in message.lower():
                parts = message.lower().split(keyword, 1)
                if len(parts) > 1:
                    cmd = parts[1].strip()
                    if cmd.startswith(":"):
                        cmd = cmd[1:].strip()
                    return cmd
        return ""

# Global instance
assistant = CodingAssistant()