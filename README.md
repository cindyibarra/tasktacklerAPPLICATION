# Task Tackler - Streamlit Version

A modern, interactive task management application built with Streamlit that replicates the exact functionality and design of the original HTML version.

## Features

- **Dashboard**: Overview of upcoming deadlines, study history, and weekly study hours
- **AI Smart Calendar**: Interactive calendar with today's schedule
- **Focus Timer**: Pomodoro-style timer for focused study sessions
- **Motivation Zone**: Daily quotes, streak tracking, and achievement statistics

## Installation

1. **Clone or download the project files**
   ```bash
   # If you have git installed
   git clone <repository-url>
   cd task-tackler-streamlit
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   streamlit run app.py
   ```

4. **Open your browser**
   - The app will automatically open at `http://localhost:8501`
   - If it doesn't open automatically, copy the URL from the terminal

## Requirements

- Python 3.7 or higher
- Streamlit 1.28.1
- streamlit-option-menu 0.3.6
- pandas 2.1.3
- plotly 5.17.0

## Usage

### Navigation
- Use the sidebar menu to navigate between different sections
- The current page is highlighted in purple
- All pages maintain the same visual design as the original HTML version

### Dashboard
- View upcoming deadlines with priority badges
- Check your study history in a clean table format
- Monitor weekly study hours in an interactive grid
- Quick access to the AI Smart Calendar

### AI Smart Calendar
- Navigate between months using the arrow buttons
- View today's schedule in the right panel
- Current day is highlighted in blue

### Focus Timer
- Start, pause, and reset the 25-minute Pomodoro timer
- Timer runs in real-time with visual feedback
- Automatic completion notification

### Motivation Zone
- Daily inspirational quotes
- Streak tracking and motivation
- Achievement statistics in an organized grid

## Customization

The application uses the same color scheme and styling as the original HTML version:
- **Primary Colors**: Purple gradient (#667eea to #764ba2)
- **Accent Colors**: Red-orange gradient for streaks (#ff6b6b to #ee5a24)
- **Typography**: Segoe UI font family
- **Layout**: Responsive grid system with cards and rounded corners

## File Structure

```
task-tackler-streamlit/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Troubleshooting

### Common Issues

1. **Port already in use**
   - If port 8501 is busy, Streamlit will automatically use the next available port
   - Check the terminal output for the correct URL

2. **Missing dependencies**
   - Make sure all packages are installed: `pip install -r requirements.txt`
   - If you encounter version conflicts, try: `pip install --upgrade -r requirements.txt`

3. **Timer not working**
   - The timer uses Streamlit's session state and rerun functionality
   - If the timer seems stuck, try refreshing the page

### Performance Notes

- The application is optimized for modern browsers
- Timer functionality works best with a stable internet connection
- All data is stored in session state and resets when the page is refreshed

## Development

To modify the application:

1. Edit `app.py` to change functionality or add new features
2. Modify the CSS in the `st.markdown()` sections to adjust styling
3. Add new pages by extending the navigation menu and adding corresponding elif blocks

## License

This project is created for educational purposes and maintains the same design and functionality as the original HTML version.
