# FestFlow - College Event Management System

A comprehensive web application designed to streamline college event organization, participation, and memory sharing. Built with Streamlit, FestFlow provides an intuitive platform for managing all aspects of campus events.

## 🎓 Overview

FestFlow addresses the challenges of fragmented event management in educational institutions by offering a centralized platform where students and faculty can discover events, share memories, and provide feedback - all in one place.

### Key Problems Solved:
- **Centralized Event Information** - No more scattered event details across multiple platforms
- **Efficient Memory Preservation** - Organized photo galleries for each event
- **Structured Feedback Collection** - Systematic gathering of participant insights
- **Enhanced Event Visibility** - Improved promotion and participation tracking

## ✨ Features

### 🎪 Event Management
- Create and manage college events with detailed information
- Categorize events (Technical, Cultural, Sports, Workshops, Seminars)
- Event calendar and upcoming highlights
- Organizer and venue information

### 📸 Memory Sharing
- Upload and organize event photos
- Event-specific galleries
- User attribution and captions
- Community memory building

### 💬 Feedback System
- Structured feedback collection
- Event ratings and suggestions
- Categorized feedback types
- Continuous improvement mechanism

### 📊 Dashboard & Analytics
- Real-time event statistics
- Participation metrics
- System overview with key insights
- Upcoming events preview

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/festflow.git
   cd festflow
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   streamlit run app.py
   ```

5. **Access the application**
   Open your browser and navigate to `http://localhost:8501`

### Required Packages
Create a `requirements.txt` file with:
```txt
streamlit==1.28.0
Pillow==10.0.0
```

## 📁 Project Structure

```
festflow/
│
├── app.py                 # Main application file
├── requirements.txt       # Python dependencies
├── events.json           # Event data storage
├── images.json           # Image metadata storage
├── feedback.json         # Feedback data storage
├── images/               # Uploaded images directory
│   └── (uploaded images)
├── README.md             # Project documentation
└── assets/               # Static assets (if any)
    └── (icons, images)
```

## 🎯 Usage Guide

### For Students:
1. **Browse Events**: Check the Events & Activities page to discover upcoming events
2. **Share Memories**: Upload photos from events you attend
3. **View Gallery**: Relive moments through the event gallery
4. **Provide Feedback**: Share suggestions for future events

### For Event Organizers:
1. **Create Events**: Add new events with detailed information
2. **Manage Content**: Organize event details and updates
3. **Collect Feedback**: Gather participant insights for improvement
4. **Track Engagement**: Monitor event participation through statistics

## 🛠️ Technical Details

### Architecture
- **Frontend**: Streamlit with custom CSS
- **Data Storage**: JSON-based local database
- **Image Handling**: Local file system with metadata tracking
- **UI Framework**: Custom components with responsive design

### Key Components
- **Event Management Module**: CRUD operations for events
- **Image Gallery System**: File upload and organization
- **Feedback Engine**: Structured feedback collection and storage
- **Dashboard Analytics**: Real-time statistics and metrics

### Data Models
```python
# Event Structure
{
    "id": int,
    "name": str,
    "category": str,
    "date": str,
    "venue": str,
    "description": str,
    "organizer": str,
    "created_at": str
}

# Image Structure
{
    "id": int,
    "event_id": int,
    "filename": str,
    "uploader": str,
    "description": str,
    "file_path": str,
    "uploaded_at": str
}

# Feedback Structure
{
    "id": int,
    "name": str,
    "email": str,
    "type": str,
    "event_suggestion": str,
    "message": str,
    "rating": int,
    "submitted_at": str
}
```

## 🎨 Customization

### Adding New Event Categories
Modify the category options in the event creation form:
```python
event_category = st.selectbox(
    "Category*",
    ["Technical Fest", "Cultural Fest", "Sports", "Workshop", "Seminar", "Other"]
)
```

### Styling Customization
Update the CSS in the main application file to match your institution's branding:
- Primary colors
- Font families
- Logo and branding elements

### Adding New Features
The modular architecture makes it easy to extend functionality:
- Add notification systems
- Implement user authentication
- Integrate with college calendars
- Add advanced analytics

## 📊 API Endpoints (Future Enhancement)

Planned REST API endpoints for mobile application integration:
```
GET    /api/events          # List all events
POST   /api/events          # Create new event
GET    /api/events/{id}     # Get specific event
GET    /api/images          # List all images
POST   /api/images          # Upload new image
GET    /api/feedback        # List all feedback
POST   /api/feedback        # Submit new feedback
```

## 🤝 Contributing

We welcome contributions from the community! Here's how you can help:

1. **Report Bugs**: Open an issue with detailed description
2. **Suggest Features**: Share your ideas for new features
3. **Code Contributions**: Submit pull requests for improvements
4. **Documentation**: Help improve documentation and tutorials

### Development Setup
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🏆 Acknowledgments

- **Streamlit** - For the amazing web application framework
- **Pillow** - For image processing capabilities
- **Academic Community** - For feedback and feature suggestions

## 📞 Support

For support and questions:
- 📧 Email: support@festflow.edu
- 🐛 Issues: [GitHub Issues](https://github.com/your-username/festflow/issues)
- 💬 Discussions: [GitHub Discussions](https://github.com/your-username/festflow/discussions)

## 🔮 Roadmap

### Phase 1 (Current)
- [x] Basic event management
- [x] Image gallery system
- [x] Feedback collection
- [x] Dashboard analytics

### Phase 2 (In Progress)
- [ ] User authentication system
- [ ] Email notifications
- [ ] Advanced search and filters
- [ ] Export capabilities

### Phase 3 (Planned)
- [ ] Mobile application
- [ ] Calendar integration
- [ ] Advanced analytics dashboard
- [ ] Social features

---

<div align="center">

**Made with ❤️ for the Academic Community**

*Transforming campus events, one celebration at a time* 🎉

</div>