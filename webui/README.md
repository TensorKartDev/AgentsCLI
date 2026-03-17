# Web UI for Agent Creation

This project provides a web-based tool for creating agents using a user-friendly interface.

## Structure

- `frontend/`: React app for the UI
- `backend/`: FastAPI app for API endpoints

## Setup

### Frontend
1. Navigate to `frontend/`
2. Run `npx create-react-app .` to initialize the React app
3. Start the development server with `npm start`

### Backend
1. Navigate to `backend/`
2. Install FastAPI and Uvicorn: `pip install fastapi uvicorn`
3. Start the backend server: `uvicorn main:app --reload`

## Sample Workflow
- Use the frontend form to create agent configurations
- The backend provides endpoints to validate and save agent data

## Customization
Add more fields, validation, and features as needed for your agent creation workflow.
