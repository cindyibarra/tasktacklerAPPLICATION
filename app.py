import streamlit as st
import datetime
import time
from datetime import date, timedelta

# Page configuration
st.set_page_config(
    page_title="Task Tackler - Study Dashboard",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    .sidebar .sidebar-content {
        background: white;
    }
    
    .streak-card {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
        color: white;
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        margin: 10px 0;
    }
    
    .card {
        background: white;
        padding: 25px;
        border-radius: 15px;
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        margin: 10px 0;
    }
    
    .nav-item {
        padding: 12px 15px;
        margin: 5px 0;
        border-radius: 10px;
        cursor: pointer;
        transition: all 0.3s ease;
    }
    
    .nav-item:hover {
        background: #f8f9fa;
    }
    
    .nav-item.active {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
    }
    
    .timer-display {
        font-size: 72px;
        font-weight: bold;
        text-align: center;
        font-family: 'Courier New', monospace;
        margin: 20px 0;
    }
    
    .day-cell {
        background: #f8f9fa;
        padding: 10px;
        border-radius: 8px;
        text-align: center;
        margin: 2px;
    }
    
    .day-cell.today {
        background: #667eea;
        color: white;
    }
    
    .motivation-quote {
        background: #f8f9fa;
        padding: 25px;
        border-radius: 15px;
        border-left: 5px solid #667eea;
        margin: 15px 0;
    }
    
    .stat-card {
        background: #f8f9fa;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        margin: 5px;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'page' not in st.session_state:
    st.session_state.page = 'dashboard'
if 'timer_running' not in st.session_state:
    st.session_state.timer_running = False
if 'timer_time' not in st.session_state:
    st.session_state.timer_time = 25 * 60  # 25 minutes in seconds
if 'timer_start' not in st.session_state:
    st.session_state.timer_start = None

# Calendar functions
def generate_calendar(year, month):
    first_day = datetime.date(year, month, 1)
    last_day = datetime.date(year, month + 1, 1) - datetime.timedelta(days=1) if month < 12 else datetime.date(year + 1, 1, 1) - datetime.timedelta(days=1)
    
    # Get the first day of the calendar (including previous month)
    calendar_start = first_day - datetime.timedelta(days=first_day.weekday())
    
    # Generate calendar grid
    calendar_days = []
    current_day = calendar_start
    
    for week in range(6):
        week_days = []
        for day in range(7):
            week_days.append(current_day.day)
            current_day += datetime.timedelta(days=1)
        calendar_days.append(week_days)
    
    return calendar_days

def get_month_name(month):
    return datetime.date(1900, month, 1).strftime('%B')

# Timer functions
def update_timer():
    if st.session_state.timer_running and st.session_state.timer_time > 0:
        elapsed = time.time() - st.session_state.timer_start
        st.session_state.timer_time = max(0, 25 * 60 - int(elapsed))
        
        if st.session_state.timer_time == 0:
            st.session_state.timer_running = False
            st.success("🎉 Focus session completed!")

def format_time(seconds):
    minutes = seconds // 60
    seconds = seconds % 60
    return f"{minutes:02d}:{seconds:02d}"

# Sidebar
with st.sidebar:
    st.markdown("""
    <div style="display: flex; align-items: center; gap: 15px; margin-bottom: 30px;">
        <div style="width: 40px; height: 40px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                    border-radius: 10px; display: flex; align-items: center; justify-content: center; 
                    color: white; font-weight: bold; font-size: 18px;">TT</div>
        <h1 style="font-size: 24px; font-weight: 700; color: #333; margin: 0;">Task Tackler</h1>
    </div>
    """, unsafe_allow_html=True)
    
    # Streak card
    st.markdown("""
    <div class="streak-card">
        <div style="font-size: 14px; opacity: 0.9;">Current Streak</div>
        <div style="font-size: 32px; font-weight: 700; margin: 10px 0;">3 Days</div>
        <div style="font-size: 24px;">🔥</div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### Main Menu")
    
    # Navigation
    nav_options = {
        "📊 Dashboard": "dashboard",
        "📅 AI Smart Calendar": "calendar", 
        "⏱️ Focus Timer": "timer",
        "💪 Motivation Zone": "motivation"
    }
    
    for nav_text, nav_value in nav_options.items():
        is_active = st.session_state.page == nav_value
        active_class = "active" if is_active else ""
        
        st.markdown(f"""
        <div class="nav-item {active_class}" onclick="window.location.href = '?page={nav_value}'" style="cursor: pointer;">
            {nav_text}
        </div>
        """, unsafe_allow_html=True)
    
    # User profile
    st.markdown("---")
    st.markdown("""
    <div style="display: flex; align-items: center; gap: 10px; padding: 10px;">
        <div style="width: 35px; height: 35px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                    border-radius: 50%; display: flex; align-items: center; justify-content: center; 
                    color: white; font-weight: bold; font-size: 14px;">JS</div>
        <div>
            <div style="font-weight: 600;">John Santos</div>
            <div style="font-size: 12px; color: #666;">Student</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# Main content based on selected page
if st.session_state.page == "dashboard":
    st.title("📊 Dashboard")
    
    # Two column layout
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Upcoming Deadlines
        st.markdown("### 📅 Upcoming Deadlines")
        deadlines = [
            {"subject": "System Fundamentals", "due": "Oct 5, 2024", "days_left": "Tomorrow"},
            {"subject": "Application Devt.", "due": "Oct 6, 2024", "days_left": "2 days"},
            {"subject": "Rizal", "due": "Oct 4, 2024", "days_left": "Today"}
        ]
        
        for deadline in deadlines:
            with st.container():
                st.markdown(f"""
                <div style="display: flex; justify-content: space-between; align-items: center; 
                            padding: 15px 0; border-bottom: 1px solid #e9ecef;">
                    <div>
                        <div style="font-weight: 600;">{deadline['subject']}</div>
                        <div style="font-size: 14px; color: #6c757d;">Due: {deadline['due']}</div>
                    </div>
                    <span style="background: #ff6b6b; color: white; padding: 4px 12px; 
                                border-radius: 20px; font-size: 12px; font-weight: 600;">
                        {deadline['days_left']}
                    </span>
                </div>
                """, unsafe_allow_html=True)
        
        # Study History
        st.markdown("### 📚 Study History")
        study_data = [
            {"date": "Sept 29", "subject": "System Fundamentals", "hours": "4h"},
            {"date": "Oct 2", "subject": "Application Devt.", "hours": "7h"},
            {"date": "Oct 1", "subject": "Rizal", "hours": "2h"}
        ]
        
        for study in study_data:
            with st.container():
                st.markdown(f"""
                <div style="display: flex; justify-content: space-between; align-items: center; 
                            padding: 12px 0; border-bottom: 1px solid #e9ecef;">
                    <div style="font-weight: 600; width: 100px;">{study['date']}</div>
                    <div style="flex: 1;">{study['subject']}</div>
                    <span style="background: #667eea; color: white; padding: 4px 12px; 
                                border-radius: 20px; font-size: 12px; font-weight: 600;">
                        {study['hours']}
                    </span>
                </div>
                """, unsafe_allow_html=True)
    
    with col2:
        # Weekly Study Hours
        st.markdown("### 📊 Weekly Study Hours")
        week_days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        week_hours = ["4h", "5h", "6h", "7h", "8h", "9h", "10h"]
        
        cols = st.columns(7)
        for i, col in enumerate(cols):
            with col:
                st.markdown(f"""
                <div class="day-cell">
                    <div style="font-size: 12px; color: #6c757d;">{week_days[i]}</div>
                    <div style="font-size: 16px; font-weight: 600;">{week_hours[i]}</div>
                </div>
                """, unsafe_allow_html=True)
        
        # Mini Calendar
        st.markdown("### 🤖 AI Smart Calendar")
        today = datetime.date.today()
        calendar_days = generate_calendar(today.year, today.month)
        
        # Day headers
        day_headers = st.columns(7)
        days = ["S", "M", "T", "W", "T", "F", "S"]
        for i, col in enumerate(day_headers):
            with col:
                st.markdown(f"<div style='text-align: center; font-weight: 600; font-size: 12px; color: #6c757d;'>{days[i]}</div>", unsafe_allow_html=True)
        
        # Calendar days
        for week in calendar_days:
            cols = st.columns(7)
            for i, (col, day) in enumerate(zip(cols, week)):
                with col:
                    is_today = (day == today.day and today.month == today.month)
                    today_class = "today" if is_today else ""
                    st.markdown(f"""
                    <div class="day-cell {today_class}">
                        {day}
                    </div>
                    """, unsafe_allow_html=True)

elif st.session_state.page == "calendar":
    st.title("📅 AI Smart Calendar")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Full Calendar
        today = datetime.date.today()
        calendar_days = generate_calendar(today.year, today.month)
        
        st.markdown(f"### {get_month_name(today.month)} {today.year}")
        
        # Day headers
        day_headers = st.columns(7)
        days = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
        for i, col in enumerate(day_headers):
            with col:
                st.markdown(f"<div style='text-align: center; font-weight: 600; font-size: 12px; color: #6c757d;'>{days[i][:3]}</div>", unsafe_allow_html=True)
        
        # Calendar days
        for week in calendar_days:
            cols = st.columns(7)
            for i, (col, day) in enumerate(zip(cols, week)):
                with col:
                    is_today = (day == today.day and today.month == today.month)
                    today_class = "today" if is_today else ""
                    st.markdown(f"""
                    <div class="day-cell {today_class}" style="min-height: 60px; display: flex; align-items: center; justify-content: center;">
                        <div>{day}</div>
                    </div>
                    """, unsafe_allow_html=True)
    
    with col2:
        # Today's Schedule
        st.markdown("### 📋 Today's Schedule")
        schedule = [
            {"time": "08:00 AM", "task": "System Study Session"},
            {"time": "10:00 AM", "task": "System Fundamentals"},
            {"time": "01:00 PM", "task": "Application Making"},
            {"time": "03:00 PM", "task": "Application Devt."},
            {"time": "05:00 PM", "task": "History Research"},
            {"time": "07:00 PM", "task": "Rizal History"},
            {"time": "08:00 PM", "task": "Focus Timer Session"},
            {"time": "09:00 PM", "task": "Review & Planning"},
            {"time": "10:00 PM", "task": "Daily Reflection"}
        ]
        
        for item in schedule:
            with st.container():
                st.markdown(f"""
                <div style="display: flex; align-items: center; gap: 15px; padding: 10px 0; border-bottom: 1px solid #e9ecef;">
                    <div style="font-weight: 600; color: #333; min-width: 80px; font-size: 14px;">{item['time']}</div>
                    <div style="color: #495057; font-size: 14px;">{item['task']}</div>
                </div>
                """, unsafe_allow_html=True)

elif st.session_state.page == "timer":
    st.title("⏱️ Focus Timer")
    
    # Update timer if running
    if st.session_state.timer_running:
        update_timer()
    
    # Timer display
    st.markdown(f'<div class="timer-display">{format_time(st.session_state.timer_time)}</div>', unsafe_allow_html=True)
    st.markdown('<div style="text-align: center; font-size: 18px; color: #6c757d; font-style: italic; margin: 20px 0;">Focus now, succeed later!</div>', unsafe_allow_html=True)
    
    # Timer controls
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🚀 Start", use_container_width=True):
            if not st.session_state.timer_running:
                st.session_state.timer_running = True
                st.session_state.timer_start = time.time()
    
    with col2:
        if st.button("⏸️ Pause", use_container_width=True):
            st.session_state.timer_running = False
    
    with col3:
        if st.button("🔄 Reset", use_container_width=True):
            st.session_state.timer_running = False
            st.session_state.timer_time = 25 * 60

elif st.session_state.page == "motivation":
    st.title("💪 Motivation Zone")
    
    # Daily Quote
    st.markdown("""
    <div class="motivation-quote">
        <div style="font-size: 20px; font-style: italic; color: #495057; line-height: 1.6; margin-bottom: 15px;">
            "Believe in yourself! You are capable of amazing things when you put your mind to it. Every small step forward is progress worth celebrating."
        </div>
        <div style="font-weight: 600; color: #667eea; text-align: center;">Daily Quote of the Day</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Streak Motivation
    st.markdown("""
    <div style="background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%); color: white; 
                padding: 25px; border-radius: 15px; text-align: center; margin: 20px 0;">
        <div style="font-size: 24px; font-weight: 700; margin-bottom: 10px;">Day 3 Streak - Keep going! 🔥</div>
        <div>You're building amazing habits!</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Statistics
    st.markdown("### 📊 Your Progress")
    stats_cols = st.columns(4)
    
    stats = [
        {"value": "15", "label": "Tasks Completed"},
        {"value": "48h", "label": "Total Study Time"},
        {"value": "87%", "label": "Focus Rate"},
        {"value": "12", "label": "Goals Achieved"}
    ]
    
    for i, col in enumerate(stats_cols):
        with col:
            st.markdown(f"""
            <div class="stat-card">
                <div style="font-size: 32px; font-weight: 700; color: #667eea; margin-bottom: 10px;">{stats[i]['value']}</div>
                <div style="font-size: 14px; color: #6c757d; font-weight: 600;">{stats[i]['label']}</div>
            </div>
            """, unsafe_allow_html=True)

# Handle page navigation from URL parameters
query_params = st.experimental_get_query_params()
if 'page' in query_params:
    st.session_state.page = query_params['page'][0]

# Auto-refresh for timer
if st.session_state.timer_running:
    time.sleep(1)
    st.experimental_rerun()