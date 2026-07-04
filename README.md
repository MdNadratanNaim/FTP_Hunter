# FTP Hunter
[Note: No AI tools used]

FTP Hunter is a Python-based tool designed to identify and verify active servers from provided lists. It checks the availability of servers across different categories (TV, FTP, and International) and generates a user-friendly HTML report of the active servers.

## Features

- **Asynchronous Scanning**: Uses `aiohttp` and `asyncio` to concurrently check multiple servers, significantly reducing the time required for scanning.
- **Categorized Lists**: Supports multiple server categories stored in separate text files.
- **Automated Reporting**: Automatically generates an HTML page containing links to all discovered active servers.
- **Simple GUI**: A Tkinter-based graphical user interface for easy operation.

## Project Structure

- `main.py`: Entry point of the application.
- `GUI.py`: Handles the graphical user interface.
- `Server_status.py`: Contains the core logic for checking server availability.
- `Create_html.py`: Generates the HTML report of active servers.
- `All_servers/`: Directory containing the source lists of servers (`tv_data.txt`, `ftp_data.txt`, `international_data.txt`).
- `Active_servers/`: Directory where the verified active servers and the final HTML report are stored.

## Getting Started

### Prerequisites

- Python 3.x
- `aiohttp` (and its dependencies)

### Installation

1. Clone the repository or download the source code.
2. Install the required dependencies:
   ```bash
   # Create a virtual environment
   python -m venv venv

   # Activate the virtual environment
   venv\Scripts\activate       # For windows
   source venv/bin/activate    # For MacOS / Linux

   # Install requirements
   pip install -r requirements.txt"
   ```

### Usage

1. Run the application:
   ```bash
   python main.py
   ```
2. Use the **"Update Server List"** button to start scanning the servers listed in the `All_servers` directory.
3. Once the scan is complete, click **"Show Server List"** to open the generated HTML report in your default web browser.

## How it Works

1. The application reads server addresses from `All_servers/tv_data.txt`, `All_servers/ftp_data.txt`, and `All_servers/international_data.txt`.
2. It attempts to establish a connection to each server using an asynchronous HTTP GET request.
3. Servers that respond successfully are marked as "active" and saved to corresponding files in the `Active_servers/` directory.
4. An HTML file is then created, organizing these active servers into clickable links for easy access.
