# Quick Start Guide

## Prerequisites Check

- [ ] Flutter SDK installed (`flutter --version`)
- [ ] Python 3.9+ installed (`python --version`)
- [ ] Supabase project created
- [ ] Supabase service role key obtained

## Step 1: Database Setup

1. Go to your Supabase project SQL Editor
2. Run the SQL schema from README.md to create the `tasks` table
3. Verify RLS policies are in place

## Step 2: Backend Setup (5 minutes)

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt

# Create .env file
echo SUPABASE_URL=https://jczsxfqwvmcsszviemth.supabase.co > .env
echo SUPABASE_SERVICE_ROLE_KEY=your_key_here >> .env

# Run server
uvicorn app.main:app --reload
```

Backend should be running at `http://localhost:8000`

## Step 3: Flutter App Setup (5 minutes)

```bash
cd app
flutter pub get
flutter run -d chrome  # For web
# OR
flutter run -d android  # For Android
```

## Step 4: Test the App

1. Open the app (web or Android)
2. Register a new account
3. Create a task
4. Test editing and deleting tasks

## Troubleshooting

### Backend won't start
- Check `.env` file exists and has correct values
- Verify virtual environment is activated
- Check port 8000 is not in use

### Flutter app errors
- Run `flutter clean && flutter pub get`
- Check Supabase URL and anon key in `lib/config/supabase_config.dart`
- Verify Supabase project is active

### Authentication issues
- Check Supabase Auth is enabled in your project
- Verify email/password provider is enabled
- Check Supabase project URL matches config

## Next Steps

- Customize the UI theme in `app/lib/main.dart`
- Add more task filters and views
- Implement task categories or tags
- Add task reminders/notifications

