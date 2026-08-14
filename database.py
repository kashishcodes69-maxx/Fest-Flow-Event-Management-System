import json
import os
from datetime import datetime

# Simple file-based database (no complex setup needed)
class EventDatabase:
    def __init__(self):
        self.events_file = "events.json"
        self.images_file = "images.json"
        self.feedback_file = "feedback.json"
        self._init_files()
    
    def _init_files(self):
        # Create files if they don't exist
        for file in [self.events_file, self.images_file, self.feedback_file]:
            if not os.path.exists(file):
                with open(file, 'w') as f:
                    json.dump([], f)
    
    def _read_json(self, filename):
        with open(filename, 'r') as f:
            return json.load(f)
    
    def _write_json(self, filename, data):
        with open(filename, 'w') as f:
            json.dump(data, f, indent=4)
    
    # Event methods
    def add_event(self, event_data):
        events = self._read_json(self.events_file)
        event_data['id'] = len(events) + 1
        event_data['created_at'] = datetime.now().isoformat()
        events.append(event_data)
        self._write_json(self.events_file, events)
        return event_data
    
    def get_events(self):
        return self._read_json(self.events_file)
    
    def get_event_by_id(self, event_id):
        events = self.get_events()
        for event in events:
            if event['id'] == event_id:
                return event
        return None
    
    # Image methods
    def add_image(self, image_data):
        images = self._read_json(self.images_file)
        image_data['id'] = len(images) + 1
        image_data['uploaded_at'] = datetime.now().isoformat()
        images.append(image_data)
        self._write_json(self.images_file, images)
        return image_data
    
    def get_images(self, event_id=None):
        images = self._read_json(self.images_file)
        if event_id:
            return [img for img in images if img['event_id'] == event_id]
        return images
    
    # Feedback methods
    def add_feedback(self, feedback_data):
        feedbacks = self._read_json(self.feedback_file)
        feedback_data['id'] = len(feedbacks) + 1
        feedback_data['submitted_at'] = datetime.now().isoformat()
        feedbacks.append(feedback_data)
        self._write_json(self.feedback_file, feedbacks)
        return feedback_data
    
    def get_feedback(self):
        return self._read_json(self.feedback_file)