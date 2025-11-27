"""
Central Backend Launcher for EcoLCA Pro
Initializes and runs both Aluminum and Copper LCA backends simultaneously
"""

import subprocess
import sys
import time
import logging
from pathlib import Path
from threading import Thread
import signal
import os

# Set UTF-8 encoding for Windows
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')
    # Set console to UTF-8
    os.system('chcp 65001 > nul')

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Get the project root directory
PROJECT_ROOT = Path(__file__).parent.parent
BACKEND_DIR = Path(__file__).parent
PYTHON_EXECUTABLE = sys.executable

class BackendProcess:
    """Manages individual backend process"""
    
    def __init__(self, name, app_path, port):
        self.name = name
        self.app_path = app_path
        self.port = port
        self.process = None
        self.thread = None
        
    def start(self):
        """Start the backend in a separate thread"""
        self.thread = Thread(target=self._run, daemon=True)
        self.thread.start()
        logger.info(f"✅ Started {self.name} backend thread (port {self.port})")
        
    def _run(self):
        """Run the backend process"""
        try:
            logger.info(f"🚀 Launching {self.name} backend...")
            
            # Set environment for subprocess to use UTF-8
            env = os.environ.copy()
            env['PYTHONIOENCODING'] = 'utf-8'
            
            self.process = subprocess.Popen(
                [PYTHON_EXECUTABLE, str(self.app_path)],
                cwd=self.app_path.parent,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                bufsize=1,
                encoding='utf-8',
                errors='replace',
                env=env
            )
            
            # Stream output
            for line in self.process.stdout:
                try:
                    print(f"[{self.name}] {line}", end='')
                except UnicodeEncodeError:
                    # Fallback for characters that can't be printed
                    safe_line = line.encode('ascii', 'replace').decode('ascii')
                    print(f"[{self.name}] {safe_line}", end='')
                
        except Exception as e:
            logger.error(f"❌ Error running {self.name} backend: {e}")
            
    def stop(self):
        """Stop the backend process"""
        if self.process:
            logger.info(f"🛑 Stopping {self.name} backend...")
            self.process.terminate()
            try:
                self.process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                self.process.kill()
            logger.info(f"✅ {self.name} backend stopped")

class CentralBackend:
    """Central backend manager for all LCA services"""
    
    def __init__(self):
        self.backends = []
        self.running = False
        
    def initialize(self):
        """Initialize all backend processes"""
        logger.info("=" * 60)
        logger.info("🌟 EcoLCA Pro - Central Backend Launcher")
        logger.info("=" * 60)
        
        # Define backend configurations
        backend_configs = [
            {
                'name': 'Aluminum',
                'app_path': BACKEND_DIR / 'aluminum' / 'app.py',
                'port': 5000
            },
            {
                'name': 'Copper',
                'app_path': BACKEND_DIR / 'copper' / 'app.py',
                'port': 5001
            }
        ]
        
        # Verify backend files exist
        for config in backend_configs:
            if not config['app_path'].exists():
                logger.error(f"❌ {config['name']} backend not found at {config['app_path']}")
                sys.exit(1)
        
        # Create backend processes
        for config in backend_configs:
            backend = BackendProcess(
                name=config['name'],
                app_path=config['app_path'],
                port=config['port']
            )
            self.backends.append(backend)
            
        logger.info(f"📦 Initialized {len(self.backends)} backend services")
        
    def start(self):
        """Start all backend services"""
        logger.info("\n🚀 Starting all backend services...\n")
        
        for backend in self.backends:
            backend.start()
            time.sleep(2)  # Stagger startup to avoid port conflicts
            
        self.running = True
        
        # Display status
        time.sleep(3)
        logger.info("\n" + "=" * 60)
        logger.info("✅ All backends are running!")
        logger.info("=" * 60)
        logger.info("\n📡 Backend Services:")
        for backend in self.backends:
            logger.info(f"   • {backend.name:12} → http://localhost:{backend.port}")
        logger.info("\n🔧 Health Checks:")
        for backend in self.backends:
            logger.info(f"   • {backend.name:12} → http://localhost:{backend.port}/api/health")
        logger.info("\n🌐 Frontend: http://localhost:3000")
        logger.info("\n⌨️  Press Ctrl+C to stop all backends")
        logger.info("=" * 60 + "\n")
        
    def stop(self):
        """Stop all backend services"""
        logger.info("\n\n🛑 Shutting down all backends...")
        for backend in self.backends:
            backend.stop()
        self.running = False
        logger.info("✅ All backends stopped successfully")
        
    def run(self):
        """Main run loop"""
        self.initialize()
        self.start()
        
        # Keep running until interrupted
        try:
            while self.running:
                time.sleep(1)
        except KeyboardInterrupt:
            logger.info("\n\n⚠️  Interrupt received...")
        finally:
            self.stop()

def signal_handler(sig, frame):
    """Handle interrupt signals"""
    logger.info("\n\n⚠️  Received signal to terminate...")
    sys.exit(0)

def main():
    """Main entry point"""
    # Register signal handlers
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    
    # Create and run central backend
    central = CentralBackend()
    central.run()

if __name__ == "__main__":
    main()
