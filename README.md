# Adaptive Tutor Bot

## Project Description
The Adaptive Tutor Bot is a Flask web application that leverages the Google Gemini AI to provide a personalized learning experience. Users can select a subject, receive dynamically generated problems, submit answers for evaluation, and get hints. The bot tracks user proficiency and identifies weak spots to adapt the difficulty and focus of subsequent problems.

## Features
*   **Dynamic Problem Generation:** Generates problems based on selected subject and adaptive difficulty.
*   **Intelligent Evaluation:** Evaluates user answers and identifies core concepts causing difficulty.
*   **Adaptive Learning:** Adjusts problem difficulty based on user proficiency and focuses on identified weak spots.
*   **Contextual Hints:** Provides hints or explanations of struggling concepts.
*   **Session Management:** Maintains user's subject, proficiency, and weak spots across interactions.

## Installation

### Prerequisites
*   Python 3.x
*   A Google Gemini API key

### Setup

1.  **Clone the repository:**
    ```bash
    git clone <repository_url>
    cd AdaptiveTutorBot
    ```
    (Replace `<repository_url>` with the actual URL of your GitHub repository)

2.  **Create a virtual environment (recommended):**
    ```bash
    python -m venv venv
    venv\Scripts\activate  # On Windows
    source venv/bin/activate  # On macOS/Linux
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up your Google Gemini API Key:**
    Create a `.env` file in the `AdaptiveTutorBot` directory (where `main.py` is located) and add your Gemini API key:
    ```
    GEMINI_API_KEY='your_gemini_api_key_here'
    ```
    Replace `'your_gemini_api_key_here'` with your actual API key.

## Usage

1.  **Run the application:**
    ```bash
    python main.py
    ```

2.  **Access the application:**
    Open your web browser and go to `http://127.0.0.1:5000/`

3.  **Interact with the bot:**
    *   Select a subject from the dropdown.
    *   A problem will be generated.
    *   Enter your answer and submit.
    *   Receive feedback, and if incorrect, a concept you might be struggling with.
    *   Request a hint if needed.
    *   The bot will adapt to your learning progress.

## Technologies Used
*   Flask
*   Google Gemini API
*   Python-dotenv

## Contributing
(Optional section for contribution guidelines if applicable)

## License
(Optional section for license information)
