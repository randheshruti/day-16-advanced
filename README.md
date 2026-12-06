# Real-Time Blog Comments using Socket.IO

## Project Description

This project is a real-time blog comment application
developed using Python Flask and Socket.IO.

Users can post comments and see new comments
instantly without refreshing the webpage.

## Technologies Used

- Python
- Flask
- Flask-SocketIO
- JavaScript
- HTML
- CSS
- SQLite

## Features

1. Blog homepage
2. Add new comments
3. Real-time comment updates
4. Store comments in SQLite database
5. Connection error handling
6. Automatic reconnection support

## Project Structure

- app.py - Main Flask application
- requirements.txt - Required libraries
- templates/index.html - Blog webpage
- static/style.css - Website styling
- static/script.js - Socket.IO client functionality

## How It Works

1. User enters a name and comment.
2. Client sends the comment to the server.
3. Server stores the comment in SQLite.
4. Server emits a new_comment event after saving.
5. Connected clients receive the event.
6. New comments appear without refreshing.

## Run the Project

1. Install dependencies using:

   pip install -r requirements.txt

2. Start the application:

   python app.py

3. Open in browser:

   http://127.0.0.1:5000

## Author

Student Project