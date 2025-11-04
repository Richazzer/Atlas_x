# Richazzer - Django Authentication System

A Django-based authentication system with social login support.

## Features

- Custom User Model
- Email Authentication
- Social Login (Google, Apple)
- Profile Management
- Theme Preferences

## Setup

1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/Richazzer.git
cd Richazzer
```

2. Create and activate virtual environment
```bash
python -m venv atlas_env
atlas_env\Scripts\activate
```

3. Install dependencies
```bash
pip install -r requirements.txt
```

4. Configure environment variables
```bash
cp .env.example .env
# Edit .env with your settings
```

5. Run migrations
```bash
python manage.py migrate
```

6. Run the development server
```bash
python manage.py runserver
```

## Configuration

Update `settings.py` with your social authentication credentials:

- Google OAuth2 credentials
- Apple Sign In credentials

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request