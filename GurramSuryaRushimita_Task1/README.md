# Voice Assistant – Python Project

## Internship Details
- **Organization:** Oasis Infobyte
- **Internship Track:** Python Programming
- **Task:** Task 1 – Voice Assistant
- **Language:** Python

## Project Overview

This project is a voice-controlled personal assistant developed using Python. It listens to voice commands through a microphone, recognizes spoken words, and responds using speech.

The assistant can perform basic tasks such as opening websites, searching Google, providing the current date and time, and responding to different conversational expressions.

## Features

- Voice input through a microphone.
- Speech recognition.
- Text-to-speech responses.
- Responds to greetings.
- Provides the current date and time together.
- Responds to appreciation and scolding-related phrases.
- Responds to laughter-related words.
- Opens Google.
- Opens YouTube.
- Searches Google using voice commands.
- Exits when given a goodbye or stop command.

**Note:** Laughter, appreciation, and scolding responses are triggered by recognized words and phrases, not by actual voice emotion detection.

## Technologies Used

- Python
- SpeechRecognition
- PyAudio
- pyttsx3
- Webbrowser
- Datetime

## Project Structure

```text
Python-Task1-VoiceAssistant/
│
├── main.py
├── mic_test.py
├── test_voice.wav
└── README.md
```

## Installation and Setup

### 1. Install Python

Python 3.12 is recommended for this project.

### 2. Install Required Libraries

Open the terminal and run:

```bash
pip install SpeechRecognition pyttsx3 PyAudio
```

### 3. Run the Project

Navigate to the project folder and execute:

```bash
python main.py
```

The assistant will start listening through your microphone.

## Example Voice Commands

| Voice Command | Assistant Action |
|---|---|
| Hello | Responds to greeting |
| Tell me today's date and time | Announces date and time |
| Open Google | Opens Google |
| Open YouTube | Opens YouTube |
| Search Python interview questions | Searches Google |
| You are amazing | Responds to appreciation |
| Haha, that's funny | Responds cheerfully |
| You are useless | Responds politely |
| Goodbye | Stops the assistant |

## How It Works

1. The microphone captures the user's voice.
2. SpeechRecognition converts speech into text.
3. Python processes the recognized command.
4. The assistant performs the requested action.
5. pyttsx3 converts the response into speech.

## Future Improvements

- Actual voice emotion and laughter detection.
- Improved natural language understanding.
- More advanced conversational abilities.
- Additional voice-controlled applications.

## Conclusion

This project demonstrates the practical implementation of speech recognition and text-to-speech technologies using Python. It provides a simple voice-controlled assistant that can perform everyday tasks and respond to user commands.

---

**Developed as part of the Oasis Infobyte Python Programming Internship.**