# DevTrack - Job Application Tracker

A full-stack job application tracker built with React and Django that helps you manage and track your job applications efficiently.

## Features

- **Authentication**: User registration, login, JWT authentication, protected routes
- **Dashboard**: Statistics, charts, and application overview
- **Application Management**: Add, edit, delete, and view job applications
- **Filtering & Search**: Filter by status, search by company name
- **Analytics**: Visual charts using Recharts
- **Responsive Design**: Mobile-friendly interface with Tailwind CSS

## Tech Stack

### Backend
- **Django 4.2.7** - Web framework
- **Django REST Framework** - API development
- **SimpleJWT** - JWT authentication
- **SQLite** - Database
- **CORS Headers** - Cross-origin requests

### Frontend
- **React 18** - UI framework
- **Vite** - Build tool
- **React Router** - Client-side routing
- **Axios** - HTTP client
- **Tailwind CSS** - Styling
- **Recharts** - Data visualization
- **Lucide React** - Icons

## Project Structure

```
devtrack/
├── backend/
│   ├── config/          # Django project configuration
│   ├── users/           # User management app
│   ├── applications/    # Job applications app
│   ├── requirements.txt   # Python dependencies
│   ├── manage.py        # Django management script
│   └── .env           # Environment variables
├── frontend/
│   ├── src/
│   │   ├── api/        # API service layer
│   │   ├── components/  # Reusable components
│   │   ├── context/    # React context (Auth)
│   │   ├── hooks/      # Custom hooks
│   │   ├── layouts/    # Page layouts
│   │   ├── pages/      # Page components
│   │   ├── routes/     # Route protection
│   │   ├── services/   # API services
│   │   └── utils/      # Utility functions
│   ├── package.json     # Node.js dependencies
│   └── vite.config.js  # Vite configuration
└── README.md
```

## Setup Instructions

### Prerequisites

- **Python 3.10** (required)
- **Node.js 18+** and **npm**
- **Git**

### Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate virtual environment**
   
   **Windows:**
   ```bash
   venv\Scripts\activate
   ```
   
   **Mac/Linux:**
   ```bash
   source venv/bin/activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Set up environment variables**
   
   Copy `.env.example` to `.env`:
   ```bash
   copy .env.example .env
   ```
   
   Update `.env` with your settings:
   ```env
   SECRET_KEY=your-secret-key-here
   DEBUG=True
   ALLOWED_HOSTS=localhost,127.0.0.1
   ```

6. **Run database migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

7. **Create superuser (optional)**
   ```bash
   python manage.py createsuperuser
   ```

8. **Start Django development server**
   ```bash
   python manage.py runserver
   ```

   Backend will be available at `http://localhost:8000`

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Start development server**
   ```bash
   npm run dev
   ```

   Frontend will be available at `http://localhost:3000`

## API Endpoints

### Authentication
- `POST /api/auth/register/` - User registration
- `POST /api/auth/login/` - User login
- `POST /api/auth/logout/` - User logout
- `GET /api/auth/profile/` - Get user profile
- `PUT /api/auth/profile/` - Update user profile

### Applications
- `GET /api/applications/` - List applications (supports filtering)
- `POST /api/applications/` - Create application
- `GET /api/applications/{id}/` - Get application details
- `PUT /api/applications/{id}/` - Update application
- `DELETE /api/applications/{id}/` - Delete application
- `GET /api/applications/dashboard/stats/` - Dashboard statistics
- `GET /api/applications/choices/` - Application choices

### Query Parameters
- `?status=Applied` - Filter by status
- `?search=Google` - Search by company name

## Application Status Options

- **Applied** - Application submitted
- **Online Assessment** - Technical assessment required
- **Interview** - Interview scheduled
- **Rejected** - Application rejected
- **Offer** - Job offer received

## Default Credentials

A superuser is created with:
- **Username**: admin
- **Email**: admin@example.com
- **Password**: admin123

## Usage

1. **Register a new account** or login with existing credentials
2. **Add job applications** with company, role, status, and notes
3. **Track progress** through the dashboard
4. **Filter and search** applications as needed
5. **Update application status** as you progress through the hiring process

## Development

### Running Tests

**Backend:**
```bash
python manage.py test
```

**Frontend:**
```bash
npm run test
```

### Building for Production

**Backend:**
```bash
# Set DEBUG=False in .env
# Configure production database
# Run migrations
python manage.py collectstatic
```

**Frontend:**
```bash
npm run build
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).

## Support

For issues and questions:
- Create an issue on GitHub
- Check the documentation
- Review the API endpoints

---

**Built with ❤️ for job seekers**
