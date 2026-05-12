import uvicorn
import threading
import webview
from main import app  

def run_server():
    # Runs the FastAPI server silently in the background
    uvicorn.run(app, host="127.0.0.1", port=8000, log_level="error")

if __name__ == '__main__':
    # 1. Start Server
    server_thread = threading.Thread(target=run_server)
    server_thread.daemon = True
    server_thread.start()

    # 2. Open Desktop Window pointing to localhost
    webview.create_window(
        'Secure Voting System', 
        'http://localhost:8000',
        width=1200,
        height=800,
        resizable=True
    )

    # 3. Start the UI
    webview.start(debug=True)