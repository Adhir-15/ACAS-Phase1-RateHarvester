# Forex Rate Extractor

A Python-based tool to extract historical foreign exchange rates using the Twelve Data API.

## Features
*   **Historical Data**: Fetches the past 365 days of exchange rates for requested pairs.
*   **Cross-Rate Calculation**: Automatically calculates cross-rates (e.g., ZAR -> BWP) via USD if direct pairs are unavailable.
*   **Excel Export**: Saves data to `Forex_Output.xlsx` with clean formatting.
*   **Interactive CLI**: Simple prompts for API key, currency pairs, and date range.

## Setup

1.  **Install Python**: Ensure Python 3 is installed on your system.
2.  **Get an API Key**: Sign up at [Twelve Data](https://twelvedata.com/) to get your free API key.
3.  **Set Environment Variable**: Before running the tool, you must set the `TWELVE_DATA_API_KEY` environment variable.

    *   **Windows (Command Prompt)**:
        ```cmd
        setx TWELVE_DATA_API_KEY "YOUR_API_KEY"
        ```
    *   **Windows (PowerShell)**:
        ```powershell
        $env:TWELVE_DATA_API_KEY="YOUR_API_KEY"
        ```
    *   **macOS / Linux**:
        ```bash
        export TWELVE_DATA_API_KEY="YOUR_API_KEY"
        ```

## Usage

*   **Run Interactively**:
    *   Windows: `run_forex_extractor.bat`
    *   macOS / Linux: `./run_forex_extractor.command`
*   **Run with Arguments**:
    ```bash
    python code/main.py --bases "ZAR,USD"
    ```

## Project Structure
*   `code/`: Contains all the Python source code.
*   `Forex_Output.xlsx`: The generated output file.

## Core Modules
*   **ConfigManager**: Handles user input and configuration.
*   **APIFetcher**: Manages API requests and throttling.
*   **DataSerializer**: Processes data and handles file I/O.
