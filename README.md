# AI Voice Assistant

A real-time voice AI assistant built with LiveKit Agents and Google's Gemini API. The assistant can help with weather information, web searches, and sending emails through voice commands.

## Features

- 🎤 **Voice Interaction**: Real-time voice conversations using Google's Realtime API
- 🌤️ **Weather Information**: Get current weather for any city
- 🔍 **Web Search**: Search the internet using DuckDuckGo
- 📧 **Email Sending**: Send emails through Gmail SMTP
- 🎵 **Voice Synthesis**: Natural-sounding voice responses with Charon voice model
- 🔇 **Noise Cancellation**: Built-in noise reduction for better audio quality

## Tools Available

1. **Weather Tool** - Get weather information using wttr.in API
2. **Web Search Tool** - Anonymous web search via DuckDuckGo
3. **Email Tool** - Send emails through Gmail SMTP (requires app password)

## Setup Instructions

### Prerequisites

- Python 3.8+
- Gmail account with app password enabled
- Google Cloud account with appropriate APIs enabled

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd AI-VOICE-ASSISTANT-3
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   # Copy the example file
   cp .env.example .env
   
   # Edit .env file with your actual credentials:
   # - GOOGLE_APPLICATION_CREDENTIALS
   # - GMAIL_USER 
   # - GMAIL_APP_PASSWORD
   ```

5. **Configure Google Cloud Authentication**
   - Create a Google Cloud project
   - Enable required APIs (Text-to-Speech, Speech-to-Text, etc.)
   - Download service account JSON key
   - Set path in GOOGLE_APPLICATION_CREDENTIALS

6. **Configure Gmail**
   - Enable 2-factor authentication on your Gmail account
   - Generate an app password for the assistant
   - Add credentials to .env file

### Running the Assistant

```bash
# Console mode (text and voice)
python agent.py console

# Development mode
python agent.py dev
```

## Project Structure

```
AI-VOICE-ASSISTANT-3/
├── agent.py          # Main agent configuration and entry point
├── tools.py          # Tool implementations (weather, search, email)
├── prompts.py        # AI instructions and prompts
├── requirements.txt  # Python dependencies
├── .env.example     # Environment variables template
├── .gitignore       # Git ignore rules
└── README.md        # This file
```

## How It Works

1. **Voice Input**: User speaks to the assistant
2. **Speech Recognition**: Google STT converts speech to text
3. **AI Processing**: Gemini processes the request and decides which tools to use
4. **Tool Execution**: Assistant calls appropriate tools (weather, search, email)
5. **Response Generation**: AI generates a natural response
6. **Voice Output**: Google TTS converts response to speech

## Security Notes

- Never commit `.env` files to version control
- Use app passwords instead of regular passwords for Gmail
- Store Google Cloud credentials securely
- Regularly rotate API keys and passwords

## Troubleshooting

- **Gmail authentication fails**: Check app password and 2FA settings
- **Google Cloud errors**: Verify API credentials and enabled services
- **Audio issues**: Check microphone permissions and audio drivers

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Built with [LiveKit Agents](https://github.com/livekit/agents)
- Uses Google's Gemini API for AI capabilities
- Weather data from [wttr.in](https://wttr.in)
- Web search powered by DuckDuckGo
