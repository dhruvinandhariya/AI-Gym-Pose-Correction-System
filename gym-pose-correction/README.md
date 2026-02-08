# Gym Pose Correction Project

This project implements a gym pose correction application using AI and machine learning techniques. The application provides a live interface for users to upload their workout videos and receive feedback on their poses.

## Project Structure

```
gym-pose-correction
├── src
│   ├── main.py               # Entry point for the application
│   ├── app.py                # Main application logic and routing
│   ├── data
│   │   ├── preprocess.py      # Functions for loading and preprocessing data
│   │   └── __init__.py
│   ├── models
│   │   ├── pose_model.py      # PoseModel class for building and training the model
│   │   └── __init__.py
│   ├── utils
│   │   ├── helpers.py         # Utility functions for saving and loading models
│   │   └── __init__.py
│   ├── interface
│   │   ├── flask_app.py       # Flask application setup and routing
│   │   └── templates
│   │       └── index.html     # HTML template for the web interface
│   │   └── static
│   │       └── style.css      # CSS styles for the web interface
│   └── types
│       └── index.py           # Types or interfaces used throughout the application
├── requirements.txt           # Project dependencies
└── README.md                  # Project documentation
```

## Setup Instructions

1. **Clone the repository**:
   ```
   git clone <repository-url>
   cd gym-pose-correction
   ```

2. **Install dependencies**:
   Create a virtual environment and install the required packages:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   pip install -r requirements.txt
   ```

3. **Run the application**:
   Start the Flask application:
   ```
   python src/app.py
   ```

4. **Access the web interface**:
   Open your web browser and go to `http://127.0.0.1:5000` to access the gym pose correction interface.

## Usage Guidelines

- Upload your workout videos through the web interface.
- The application will analyze your poses and provide feedback.
- You can view the results directly on the interface.

## Contributing

Contributions are welcome! Please submit a pull request or open an issue for any suggestions or improvements.

## License

This project is licensed under the MIT License. See the LICENSE file for details.