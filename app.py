import streamlit as st
import os
from PIL import Image
import json
from datetime import datetime
import random

# Page configuration with festive theme
st.set_page_config(
    page_title="FestFlow - College Events Manager",
    page_icon="🎉",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Festive CSS with animations and vibrant colors
st.markdown("""
<style>
    /* Main festive theme */
    .main-header {
        font-size: 4rem;
        background: linear-gradient(45deg, #FF6B6B, #4ECDC4, #45B7D1, #96CEB4, #FFEAA7);
        background-size: 400% 400%;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 2rem;
        font-weight: 800;
        animation: gradientShift 3s ease infinite;
    }
    
    @keyframes gradientShift {
        0% { background-position: 0% 50% }
        50% { background-position: 100% 50% }
        100% { background-position: 0% 50% }
    }
    
    /* Festive sidebar */
    .css-1d391kg {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Event cards with hover effects */
    .event-card {
        padding: 2rem;
        border-radius: 20px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        margin: 1.5rem 0;
        border: none;
        color: white;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .event-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 40px rgba(0,0,0,0.3);
    }
    
    /* Image gallery cards */
    .image-card {
        border-radius: 15px;
        overflow: hidden;
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        transition: transform 0.3s ease;
        background: white;
        margin: 1rem 0;
    }
    
    .image-card:hover {
        transform: scale(1.03);
    }
    
    /* Feedback cards */
    .feedback-card {
        padding: 1.5rem;
        border-radius: 15px;
        background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);
        margin: 1rem 0;
        border: none;
        box-shadow: 0 5px 15px rgba(0,0,0,0.1);
    }
    
    /* Stats cards */
    .stat-card {
        background: linear-gradient(135deg, #ff9a9e 0%, #fecfef 100%);
        padding: 1.5rem;
        border-radius: 15px;
        text-align: center;
        color: white;
        margin: 0.5rem;
        box-shadow: 0 5px 15px rgba(0,0,0,0.1);
    }
    
    /* Navigation buttons */
    .stButton button {
        background: linear-gradient(45deg, #FF6B6B, #4ECDC4);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.5rem 2rem;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stButton button:hover {
        transform: scale(1.05);
        box-shadow: 0 5px 15px rgba(255,107,107,0.4);
    }
    
    /* Form styling */
    .stTextInput input, .stTextArea textarea, .stSelectbox select {
        border-radius: 10px;
        border: 2px solid #e0e0e0;
        transition: border 0.3s ease;
    }
    
    .stTextInput input:focus, .stTextArea textarea:focus, .stSelectbox select:focus {
        border: 2px solid #667eea;
        box-shadow: 0 0 10px rgba(102,126,234,0.2);
    }
    
    /* Category badges */
    .category-badge {
        display: inline-block;
        padding: 0.3rem 1rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
        margin: 0.2rem;
    }
    
    .technical { background: #4ECDC4; color: white; }
    .cultural { background: #FF6B6B; color: white; }
    .sports { background: #45B7D1; color: white; }
    .workshop { background: #96CEB4; color: white; }
    .seminar { background: #FFEAA7; color: #333; }
    .other { background: #A593E0; color: white; }
    
    /* Custom info box */
    .custom-info {
        background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);
        padding: 2rem;
        border-radius: 15px;
        text-align: center;
        margin: 2rem 0;
        box-shadow: 0 5px 15px rgba(0,0,0,0.1);
    }
    
    /* Custom warning box */
    .custom-warning {
        background: linear-gradient(135deg, #ff9a9e 0%, #fecfef 100%);
        padding: 2rem;
        border-radius: 15px;
        text-align: center;
        margin: 2rem 0;
        box-shadow: 0 5px 15px rgba(0,0,0,0.1);
    }
</style>
""", unsafe_allow_html=True)

# Simple database functions
def read_json(filename):
    if os.path.exists(filename):
        with open(filename, 'r') as f:
            return json.load(f)
    return []

def write_json(filename, data):
    with open(filename, 'w') as f:
        json.dump(data, f, indent=4)

def add_event(event_data):
    events = read_json("events.json")
    event_data['id'] = len(events) + 1
    event_data['created_at'] = datetime.now().isoformat()
    events.append(event_data)
    write_json("events.json", events)
    return event_data

def get_events():
    return read_json("events.json")

def add_image(image_data):
    images = read_json("images.json")
    image_data['id'] = len(images) + 1
    image_data['uploaded_at'] = datetime.now().isoformat()
    images.append(image_data)
    write_json("images.json", images)
    return image_data

def get_images(event_id=None):
    images = read_json("images.json")
    if event_id:
        return [img for img in images if img['event_id'] == event_id]
    return images

def add_feedback(feedback_data):
    feedbacks = read_json("feedback.json")
    feedback_data['id'] = len(feedbacks) + 1
    feedback_data['submitted_at'] = datetime.now().isoformat()
    feedbacks.append(feedback_data)
    write_json("feedback.json", feedbacks)
    return feedback_data

def get_feedback():
    return read_json("feedback.json")

def get_category_badge(category):
    category_class = category.lower().replace(" ", "")
    return f'<span class="category-badge {category_class}">{category}</span>'

# Navigation with festive icons
def main():
    st.sidebar.markdown("""
    <div style="text-align: center; padding: 1rem;">
        <h1 style="color: white; font-size: 2rem;">🎊 FestFlow</h1>
        <p style="color: white; opacity: 0.8;">College Events Manager</p>
    </div>
    """, unsafe_allow_html=True)
    
    page = st.sidebar.radio(
        "Navigate Through FestFlow",
        [
            "🏠 Home Dashboard", 
            "📅 Events & Activities", 
            "📸 Share Memories", 
            "🖼️ Festival Gallery", 
            "💬 Share Feedback"
        ],
        index=0
    )
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("""
    <div style="text-align: center; color: white; opacity: 0.7;">
        <p>Let's make every event memorable! 🎉</p>
    </div>
    """, unsafe_allow_html=True)
    
    if page == "🏠 Home Dashboard":
        home_page()
    elif page == "📅 Events & Activities":
        events_info_page()
    elif page == "📸 Share Memories":
        upload_pictures_page()
    elif page == "🖼️ Festival Gallery":
        gallery_page()
    elif page == "💬 Share Feedback":
        feedback_page()

# Enhanced Home Page
def home_page():
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown('<div class="main-header">🎊 FestFlow</div>', unsafe_allow_html=True)
        st.markdown('<p style="text-align: center; font-size: 1.2rem; color: #666;">Where Every Event Becomes a Celebration! 🎉</p>', unsafe_allow_html=True)
    
    # Quick Stats with beautiful cards
    st.markdown("---")
    st.subheader("📊 Festival Dashboard")
    
    events = get_events()
    images = get_images()
    feedbacks = get_feedback()
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div class="stat-card">
            <h3>🎪</h3>
            <h2>{len(events)}</h2>
            <p>Total Events</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="stat-card">
            <h3>📸</h3>
            <h2>{len(images)}</h2>
            <p>Memories Captured</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="stat-card">
            <h3>💬</h3>
            <h2>{len(feedbacks)}</h2>
            <p>Voices Heard</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        active_events = len([e for e in events if e.get('date', '') >= datetime.now().isoformat()])
        st.markdown(f"""
        <div class="stat-card">
            <h3>🔥</h3>
            <h2>{active_events}</h2>
            <p>Upcoming Events</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Main content columns
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        <div style="padding: 2rem; background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); border-radius: 20px; color: white;">
            <h2>🎉 Welcome to FestFlow!</h2>
            <p style="font-size: 1.1rem;">Your ultimate companion for managing and celebrating college events. 
            From technical fests to cultural nights, we've got everything covered!</p>
            
            <h3>✨ Features That Shine:</h3>
            <ul style="font-size: 1rem;">
                <li>🎪 <strong>Event Discovery</strong> - Never miss a fest again</li>
                <li>📸 <strong>Memory Sharing</strong> - Capture and share moments</li>
                <li>💫 <strong>Live Gallery</strong> - Relive the excitement</li>
                <li>🎤 <strong>Voice Your Ideas</strong> - Shape future events</li>
                <li>🏆 <strong>Categories Galore</strong> - From tech to cultural</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style="padding: 2rem; background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%); border-radius: 20px; color: white;">
            <h2>🚀 Quick Start</h2>
            <ol style="font-size: 1rem;">
                <li>Check <strong>Events & Activities</strong></li>
                <li>Upload your <strong>memories</strong></li>
                <li>Browse the <strong>gallery</strong></li>
                <li>Share your <strong>feedback</strong></li>
            </ol>
            
            <div style="text-align: center; margin-top: 2rem;">
                <h3>Ready to Explore? 🎊</h3>
                <p>Click through the navigation and dive into the festivity!</p>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    # Upcoming Events Preview
    if events:
        st.markdown("---")
        st.subheader("🔥 Upcoming Highlights")
        
        upcoming_events = [e for e in events if e.get('date', '') >= datetime.now().isoformat()][:3]
        
        if upcoming_events:
            cols = st.columns(len(upcoming_events))
            for idx, event in enumerate(upcoming_events):
                with cols[idx]:
                    st.markdown(f"""
                    <div style="padding: 1.5rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                                border-radius: 15px; color: white; text-align: center;">
                        <h4>🎪 {event['name']}</h4>
                        <p><strong>📅</strong> {event.get('date', 'TBA')[:10]}</p>
                        <p><strong>🏟️</strong> {event.get('venue', 'TBA')}</p>
                        <div style="margin-top: 1rem;">
                            {get_category_badge(event.get('category', 'Other'))}
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

# Enhanced Events Page
def events_info_page():
    st.markdown('<div class="main-header">📅 Events & Activities</div>', unsafe_allow_html=True)
    
    # Add new event form with better styling
    with st.expander("🎪 Add New Festival Event", expanded=False):
        with st.form("add_event_form"):
            st.subheader("Create New Event")
            
            col1, col2 = st.columns(2)
            
            with col1:
                event_name = st.text_input("🎭 Event Name*", placeholder="e.g., Tech Fest 2024")
                event_category = st.selectbox(
                    "🏷️ Category*",
                    ["Technical Fest", "Cultural Fest", "Sports", "Workshop", "Seminar", "Other"]
                )
            
            with col2:
                event_date = st.date_input("📅 Event Date")
                event_venue = st.text_input("🏟️ Venue", placeholder="e.g., Main Auditorium")
            
            event_description = st.text_area("📝 Event Description*", placeholder="Describe the event...", height=100)
            organizer = st.text_input("👨‍💼 Organizer/Department", placeholder="e.g., Computer Science Department")
            
            submitted = st.form_submit_button("🎉 Create Event")
            
            if submitted:
                if event_name and event_description:
                    event_data = {
                        "name": event_name,
                        "category": event_category,
                        "date": event_date.isoformat() if event_date else datetime.now().isoformat(),
                        "venue": event_venue,
                        "description": event_description,
                        "organizer": organizer
                    }
                    
                    add_event(event_data)
                    st.success("🎊 Event created successfully!")
                    st.balloons()
                else:
                    st.error("Please fill in required fields (Event Name and Description)")

    # Display events with enhanced cards
    st.markdown("---")
    st.subheader("🎪 All College Events")
    
    events = get_events()
    
    if not events:
        st.markdown("""
        <div class="custom-info">
            <h2>🌟 No events yet!</h2>
            <p>Be the first to add an exciting college event!</p>
        </div>
        """, unsafe_allow_html=True)
        return
    
    for event in events:
        with st.container():
            st.markdown(f"""
            <div class="event-card">
                <div style="display: flex; justify-content: space-between; align-items: start;">
                    <div>
                        <h3 style="margin: 0; color: white;">{event['name']}</h3>
                        <p style="margin: 0.5rem 0; color: rgba(255,255,255,0.9);">
                            📅 {event.get('date', 'TBA')[:10]} | 🏟️ {event.get('venue', 'TBA')}
                        </p>
                    </div>
                    <div>
                        {get_category_badge(event.get('category', 'Other'))}
                    </div>
                </div>
                <p style="color: rgba(255,255,255,0.9); margin: 1rem 0;"><strong>👨‍💼 Organizer:</strong> {event.get('organizer', 'N/A')}</p>
                <p style="color: rgba(255,255,255,0.9);">{event['description']}</p>
            </div>
            """, unsafe_allow_html=True)

# Enhanced Upload Page
def upload_pictures_page():
    st.markdown('<div class="main-header">📸 Share Memories</div>', unsafe_allow_html=True)
    
    st.markdown("""
    <div style="background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%); padding: 2rem; border-radius: 20px; margin-bottom: 2rem;">
        <h2>🌟 Capture the Moment!</h2>
        <p>Share your favorite festival moments with the college community. Let's build a gallery of memories together! 📸</p>
    </div>
    """, unsafe_allow_html=True)
    
    events = get_events()
    
    if not events:
        st.markdown("""
        <div class="custom-warning">
            <h2>🎪 No events available yet!</h2>
            <p>Create some events first to start sharing memories.</p>
        </div>
        """, unsafe_allow_html=True)
        return
    
    event_options = {event['id']: f"{event['name']} ({event.get('date', 'TBA')[:10]})" for event in events}
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📁 Upload Details")
        selected_event_id = st.selectbox(
            "🎭 Select Event*",
            options=list(event_options.keys()),
            format_func=lambda x: event_options[x]
        )
        
        uploaded_files = st.file_uploader(
            "🖼️ Choose Festival Images*",
            type=['jpg', 'jpeg', 'png'],
            accept_multiple_files=True,
            help="Select multiple images from the event"
        )
    
    with col2:
        st.subheader("👤 Your Info")
        uploader_name = st.text_input("📛 Your Name*", placeholder="Enter your name")
        image_description = st.text_area("💬 Image Caption", placeholder="Describe this moment...", height=100)
    
    if uploaded_files and uploader_name and selected_event_id:
        if st.button("🚀 Upload Memories", use_container_width=True):
            os.makedirs("images", exist_ok=True)
            
            progress_bar = st.progress(0)
            for i, uploaded_file in enumerate(uploaded_files):
                image_path = f"images/{uploaded_file.name}"
                with open(image_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())
                
                image_data = {
                    "event_id": selected_event_id,
                    "filename": uploaded_file.name,
                    "uploader": uploader_name,
                    "description": image_description,
                    "file_path": image_path
                }
                
                add_image(image_data)
                progress_bar.progress((i + 1) / len(uploaded_files))
            
            st.success(f"🎉 Successfully uploaded {len(uploaded_files)} memories!")
            st.balloons()

# Enhanced Gallery Page
def gallery_page():
    st.markdown('<div class="main-header">🖼️ Festival Gallery</div>', unsafe_allow_html=True)
    
    images = get_images()
    events = get_events()
    
    if not images:
        st.markdown("""
        <div class="custom-info">
            <h2>📸 No memories yet!</h2>
            <p>Be the first to share festival photos and start the gallery! 🎊</p>
        </div>
        """, unsafe_allow_html=True)
        return
    
    st.markdown(f"""
    <div style="background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%); padding: 1.5rem; border-radius: 15px; margin-bottom: 2rem;">
        <h3>🌟 {len(images)} Memories and Counting!</h3>
        <p>Relive the excitement through these captured moments from various college events.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Display images in a beautiful grid
    cols = st.columns(3)
    
    for idx, image in enumerate(images):
        col = cols[idx % 3]
        
        with col:
            event_name = "Unknown Event"
            for event in events:
                if event['id'] == image['event_id']:
                    event_name = event['name']
                    break
            
            st.markdown(f"""
            <div class="image-card">
                <div style="padding: 1rem;">
            """, unsafe_allow_html=True)
            
            try:
                img = Image.open(image['file_path'])
                st.image(img, use_column_width=True)
            except:
                st.error(f"❌ Could not load: {image['filename']}")
            
            st.markdown(f"""
                <div style="padding: 1rem;">
                    <h4>📛 {image['uploader']}</h4>
                    <p><strong>🎭 Event:</strong> {event_name}</p>
                    <p>{image.get('description', 'No description')}</p>
                    <small>📅 Uploaded: {image['uploaded_at'][:10]}</small>
                </div>
            </div>
            """, unsafe_allow_html=True)

# Enhanced Feedback Page
def feedback_page():
    st.markdown('<div class="main-header">💬 Share Feedback</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("""
        <div style="background: linear-gradient(135deg, #d299c2 0%, #fef9d7 100%); padding: 2rem; border-radius: 20px;">
            <h2>🎤 Your Voice Matters!</h2>
            <p>Help us make every event better than the last. Share your thoughts, ideas, and suggestions!</p>
            <ul>
                <li>💡 Suggest new events</li>
                <li>🌟 Rate past events</li>
                <li>🚀 Share improvements</li>
                <li>❤️ Give compliments</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        with st.form("feedback_form"):
            st.subheader("📝 Share Your Thoughts")
            
            name = st.text_input("📛 Your Name*", placeholder="Enter your name")
            email = st.text_input("📧 Email (optional)", placeholder="your.email@example.com")
            
            feedback_type = st.selectbox(
                "🎯 Feedback Type*",
                ["General Feedback", "Event Suggestion", "Bug Report", "Feature Request", "Compliment"]
            )
            
            event_suggestion = st.text_input("💡 Suggested Event", placeholder="Your brilliant event idea...")
            message = st.text_area("💬 Your Message*", placeholder="Share your thoughts...", height=120)
            
            st.subheader("⭐ Rate Your Experience")
            rating = st.slider("Overall Satisfaction", 1, 5, 5, help="1 = Poor, 5 = Excellent")
            
            submitted = st.form_submit_button("🚀 Submit Feedback", use_container_width=True)
            
            if submitted:
                if name and message:
                    feedback_data = {
                        "name": name,
                        "email": email,
                        "type": feedback_type,
                        "event_suggestion": event_suggestion,
                        "message": message,
                        "rating": rating
                    }
                    
                    add_feedback(feedback_data)
                    st.success("🎉 Thank you for your valuable feedback!")
                    st.balloons()
                else:
                    st.error("Please provide at least your name and message")
    
    # Display feedback with beautiful cards
    st.markdown("---")
    st.subheader("🌟 Recent Feedback")
    
    feedbacks = get_feedback()
    
    if not feedbacks:
        st.markdown("""
        <div class="custom-info">
            <h2>💫 No feedback yet!</h2>
            <p>Be the first to share your thoughts!</p>
        </div>
        """, unsafe_allow_html=True)
        return
    
    for feedback in feedbacks[-5:]:
        stars = "⭐" * feedback['rating'] + "☆" * (5 - feedback['rating'])
        
        st.markdown(f"""
        <div class="feedback-card">
            <div style="display: flex; justify-content: between; align-items: center;">
                <h4>📛 {feedback['name']}</h4>
                <div style="margin-left: auto;">
                    <span style="background: #667eea; color: white; padding: 0.3rem 1rem; border-radius: 15px; font-size: 0.8rem;">
                        {feedback['type']}
                    </span>
                </div>
            </div>
            <p><strong>💡 Suggestion:</strong> {feedback.get('event_suggestion', 'No specific suggestion')}</p>
            <p>💬 {feedback['message']}</p>
            <div style="display: flex; justify-content: space-between; align-items: center; margin-top: 1rem;">
                <div>{stars}</div>
                <small>📅 {feedback['submitted_at'][:10]}</small>
            </div>
        </div>
        """, unsafe_allow_html=True)

# Run the app
if __name__ == "__main__":
    main() 
    
