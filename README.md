# Bus Ticket Booking System

A complete bus ticket booking application with React frontend, Python Flask backend, and Apache Spark analytics.

## Features

- Search for buses between cities
- Book tickets with passenger details
- View and manage bookings
- Analytics dashboard with booking insights
- Powered by Apache Spark for data processing

## Project Structure

```
Bus-Ticket-Booking/
├── frontend/          # React + Vite frontend
│   ├── src/
│   │   ├── components/   # React components
│   │   ├── App.jsx       # Main application component
│   │   └── main.jsx      # Entry point
│   └── package.json      # Frontend dependencies
├── backend/           # Python Flask backend
│   ├── app.py            # Main Flask application
│   ├── analytics.py      # Analytics processing
│   ├── requirements.txt  # Backend dependencies
│   └── data/             # Data storage directory
└── README.md          # This file
```

## Prerequisites

- Python 3.14+
- Node.js 16+
- npm 8+

## Installation

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the backend server:
   ```bash
   python app.py
   ```
   
   The backend will be available at http://localhost:5000

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install Node dependencies:
   ```bash
   npm install
   ```

3. Start the development server:
   ```bash
   npm run dev
   ```
   
   The frontend will be available at http://localhost:3000

## API Endpoints

- `GET /api/buses/search` - Search for available buses
- `POST /api/bookings` - Create a new booking
- `GET /api/bookings` - Get all bookings
- `DELETE /api/bookings/<id>` - Cancel a booking
- `GET /api/analytics` - Get analytics data

## Usage

1. Start both the backend and frontend servers
2. Open your browser and navigate to http://localhost:3000
3. Search for buses between cities
4. Book tickets by filling in passenger details
5. View your bookings in the "My Bookings" tab
6. Check analytics in the "Analytics Dashboard" tab

## Apache Spark Integration

The analytics module uses Apache Spark for processing booking data. The current implementation works without Spark for simplicity, but can be enhanced with Spark for larger datasets.

## Demo Script

Run the demo script to see the complete workflow:
```bash
cd backend
python demo_booking.py
```

## License

This project is for educational purposes only.