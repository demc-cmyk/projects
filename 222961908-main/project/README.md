# BookFinder – Book Search with Google Books API

## Video Demo
[Watch the demo](https://youtu.be/zZ4henUCP6U)

## Description

BookFinder is a Python application that allows users to search for books using the Google Books API. By entering a keyword, users can quickly retrieve relevant books, view them in a structured table, and optionally save the results to a CSV file. This tool is ideal for students, researchers, and book enthusiasts who want an organized and efficient way to explore books online.

## Features

- **Search by Keyword:** Enter a search term to find books matching your query.
- **Display Results:** Results are shown in a table format, including title, author, publisher, publication date, and page count.
- **CSV Export:** Optionally save your search results to a CSV file for offline use or further analysis.
- **Command-Line Interface:** Lightweight and easy to run on any system without a GUI.

## Project Structure

- **`bookfinder.py`** – The main Python script that handles:
  - User input for search keywords
  - Requests to the Google Books API
  - Formatting and displaying results in a table
  - Exporting results to a CSV file when requested
- **`requirements.txt`** – Lists Python dependencies required to run the project (`requests`, `pytest`, etc.)
- **`README.md`** – Documentation of the project, including setup, usage, and design decisions

## Design Choices

1. **Google Books API:** Used for reliability, legality, and access to comprehensive book data rather than scraping websites.
2. **Command-Line Interface:** Keeps the application lightweight and simple to use.
3. **CSV Export:** Enables users to save and manipulate results externally using Excel, Google Sheets, or other tools.
4. **Error Handling:** Includes graceful handling of network issues, empty search results, and API limits to improve user experience.

