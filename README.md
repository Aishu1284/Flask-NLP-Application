
# NLP Application

A web-based Natural Language Processing application built using Python and Flask.

## Features

- User Registration and Login
- Named Entity Recognition (NER)
- Extracts Person, Organization, Location, Date, Money and other entities
- Interactive web interface

## Technologies Used

- Python
- Flask
- spaCy
- HTML
- CSS

## Installation

1. Clone the repository:

   git clone YOUR_REPOSITORY_URL

2. Navigate to the project directory:

   cd Flask

3. Create a virtual environment:

   python -m venv .venv

4. Activate the environment:

   .venv\Scripts\activate

5. Install dependencies:

   pip install -r requirements.txt

6. Download the spaCy model:

   python -m spacy download en_core_web_sm

7. Run the application:

   python app.py

8. Open in browser:

   http://127.0.0.1:5000/

## Project Structure

- app.py - Flask application and routes
- api.py - NLP and NER functionality
- db.py - Database operations
- templates/ - HTML templates
