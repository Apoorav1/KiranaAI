"""
CLI entry point for the digital twin data loader.

Usage:
    python -m app.digital_twin.load_data
"""

import asyncio
from app.digital_twin import main

if __name__ == "__main__":
    asyncio.run(main())
