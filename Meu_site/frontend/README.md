# Notes App Frontend

This is the React frontend for the notes management system.

## Features

- User authentication (login/register)
- Dashboard with notes list
- Create, edit, delete notes
- Expandable note cards with animations
- Search notes by title
- Dark mode toggle
- Loading states and error handling
- Responsive design

## Installation

1. Navigate to the frontend directory.

2. Install dependencies:
   ```
   npm install
   ```

3. Start the development server:
   ```
   npm run dev
   ```

The app will be available at `http://localhost:5173/`

## Usage

- Register a new account or login with existing credentials
- Add new notes using the form
- Search notes by typing in the search bar
- View, edit, or delete notes in the dashboard
- Expand note cards to view full content with smooth animation
- Toggle dark mode using the button in the navbar
- Loading indicators show during API calls
- Error messages display for failed operations

## Technologies

- React 18
- Vite
- Axios for API calls
- Context API for state management
- CSS for styling with dark mode support

## API Integration

The frontend communicates with the Django backend at `http://127.0.0.1:8000/api/`. Ensure the backend is running before using the frontend.