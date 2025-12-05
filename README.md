# Task Tracker

A production-ready Task Tracker application built with Flutter (frontend) and Python FastAPI (backend), using Supabase for authentication and database.

## Features

- **Authentication**: Email/password authentication via Supabase
- **Task Management**: Create, read, update, and delete tasks
- **Task Types**: Organize tasks by Work or Personal
- **Task Status**: Track tasks as Todo, In Progress, or Done
- **Due Dates**: Set and manage task due dates
- **Rollover**: Automatically move incomplete tasks to tomorrow
- **Responsive Design**: Works on Android and Web with adaptive layouts
- **Modern UI**: Built with Material 3 design system

## Project Structure

```
TaskTracker/
├── app/                    # Flutter frontend
│   ├── lib/
│   │   ├── config/        # Configuration files
│   │   ├── domain/        # Domain models
│   │   ├── infrastructure/# Repositories and API clients
│   │   ├── application/   # State management (Riverpod)
│   │   └── presentation/  # UI pages and widgets
│   └── pubspec.yaml
├── backend/               # Python FastAPI backend
│   ├── app/
│   │   ├── api/          # API routes
│   │   ├── core/         # Configuration
│   │   ├── services/     # Business logic
│   │   └── main.py       # FastAPI app entry
│   └── requirements.txt
└── README.md
```

## Prerequisites

- Flutter SDK (>=3.0.0)
- Python 3.9+
- Supabase account with a project
- Supabase service role key (for backend)

## Setup Instructions

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:
   - On Windows:
   ```bash
   venv\Scripts\activate
   ```
   - On macOS/Linux:
   ```bash
   source venv/bin/activate
   ```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Create a `.env` file in the `backend/` directory:
```env
SUPABASE_URL=https://jczsxfqwvmcsszviemth.supabase.co
SUPABASE_SERVICE_ROLE_KEY=your_service_role_key_here
```

   **Important**: Replace `your_service_role_key_here` with your actual Supabase service role key from your Supabase project settings.

6. Run the FastAPI server:
```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

### Flutter App Setup

1. Navigate to the app directory:
```bash
cd app
```

2. Install Flutter dependencies:
```bash
flutter pub get
```

3. (Optional) Update API configuration:
   - Edit `lib/config/api_config.dart` if your FastAPI backend is running on a different URL/port

4. Run the app:

   **For Web:**
   ```bash
   flutter run -d chrome
   ```

   **For Android:**
   ```bash
   flutter run -d android
   ```

   Or use your IDE's run configuration.

## Database Schema

The application expects a `tasks` table in Supabase with the following schema:

```sql
CREATE TABLE tasks (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
  title TEXT NOT NULL,
  description TEXT,
  type TEXT NOT NULL CHECK (type IN ('work', 'personal')),
  status TEXT NOT NULL DEFAULT 'todo' CHECK (status IN ('todo', 'in_progress', 'done')),
  due_date DATE NOT NULL,
  moved_from_date DATE,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- Enable Row Level Security
ALTER TABLE tasks ENABLE ROW LEVEL SECURITY;

-- Create policy for users to see only their own tasks
CREATE POLICY "Users can view their own tasks"
  ON tasks FOR SELECT
  USING (auth.uid() = user_id);

-- Create policy for users to insert their own tasks
CREATE POLICY "Users can insert their own tasks"
  ON tasks FOR INSERT
  WITH CHECK (auth.uid() = user_id);

-- Create policy for users to update their own tasks
CREATE POLICY "Users can update their own tasks"
  ON tasks FOR UPDATE
  USING (auth.uid() = user_id);

-- Create policy for users to delete their own tasks
CREATE POLICY "Users can delete their own tasks"
  ON tasks FOR DELETE
  USING (auth.uid() = user_id);

-- Create trigger to update updated_at timestamp
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
  NEW.updated_at = NOW();
  RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER update_tasks_updated_at
  BEFORE UPDATE ON tasks
  FOR EACH ROW
  EXECUTE FUNCTION update_updated_at_column();
```

## API Endpoints

### FastAPI Backend

- `POST /api/tasks/rollover-today-to-tomorrow` - Rollover incomplete tasks from today to tomorrow
- `GET /api/tasks/summary` - Get task summary statistics for the current user (requires authentication)

## Environment Variables

### Backend (.env)
- `SUPABASE_URL` - Your Supabase project URL
- `SUPABASE_SERVICE_ROLE_KEY` - Your Supabase service role key (keep this secret!)

### Flutter App
The Supabase URL and anon key are configured in `lib/config/supabase_config.dart`. In production, consider loading these from environment variables or a secure configuration service.

## Development

### Running Tests

**Backend:**
```bash
cd backend
pytest
```

**Flutter:**
```bash
cd app
flutter test
```

### Code Generation (Flutter)

If using code generation for Riverpod:
```bash
cd app
flutter pub run build_runner build
```

## Architecture

### Flutter App
- **Domain Layer**: Pure Dart models representing business entities
- **Infrastructure Layer**: Repositories and API clients for data access
- **Application Layer**: Riverpod providers for state management
- **Presentation Layer**: UI pages and widgets

### Backend
- **API Layer**: FastAPI routes and dependencies
- **Service Layer**: Business logic and Supabase operations
- **Core Layer**: Configuration and shared utilities

## Security Notes

- Never commit `.env` files or service role keys
- The Supabase anon key is safe to use client-side (it's designed for this)
- The service role key should only be used server-side and never exposed to clients
- Row Level Security (RLS) is enabled on the tasks table to ensure users can only access their own data

## Troubleshooting

### Flutter Issues
- Ensure Flutter SDK is up to date: `flutter upgrade`
- Clean build: `flutter clean && flutter pub get`
- Check that Supabase is properly initialized

### Backend Issues
- Verify `.env` file exists and contains correct values
- Check that Supabase service role key has proper permissions
- Ensure virtual environment is activated

## License

This project is provided as-is for educational and development purposes.

