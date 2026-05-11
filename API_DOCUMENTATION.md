# DevTrack API Documentation

## Base URL

```
http://localhost:8000/api
```

## Authentication

All endpoints except `/auth/register/` and `/auth/login/` require JWT authentication.

**Authorization Header:**
```
Authorization: Bearer <access_token>
```

## Endpoints

### Authentication Endpoints

#### Register User
```http
POST /auth/register/
```

**Request Body:**
```json
{
  "email": "user@example.com",
  "username": "username",
  "password": "password123",
  "password_confirm": "password123"
}
```

**Response (201):**
```json
{
  "user": {
    "id": 1,
    "email": "user@example.com",
    "username": "username",
    "first_name": "",
    "last_name": ""
  },
  "refresh": "refresh_token_here",
  "access": "access_token_here"
}
```

#### Login User
```http
POST /auth/login/
```

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "password123"
}
```

**Response (200):**
```json
{
  "user": {
    "id": 1,
    "email": "user@example.com",
    "username": "username",
    "first_name": "",
    "last_name": ""
  },
  "refresh": "refresh_token_here",
  "access": "access_token_here"
}
```

#### Logout User
```http
POST /auth/logout/
```

**Request Body:**
```json
{
  "refresh": "refresh_token_here"
}
```

**Response (205):**
```json
{
  "message": "Successfully logged out"
}
```

#### Get User Profile
```http
GET /auth/profile/
```

**Response (200):**
```json
{
  "id": 1,
  "email": "user@example.com",
  "username": "username",
  "first_name": "John",
  "last_name": "Doe"
}
```

#### Update User Profile
```http
PUT /auth/profile/
```

**Request Body:**
```json
{
  "username": "newusername",
  "first_name": "John",
  "last_name": "Doe"
}
```

**Response (200):**
```json
{
  "id": 1,
  "email": "user@example.com",
  "username": "newusername",
  "first_name": "John",
  "last_name": "Doe"
}
```

#### Refresh Token
```http
POST /token/refresh/
```

**Request Body:**
```json
{
  "refresh": "refresh_token_here"
}
```

**Response (200):**
```json
{
  "access": "new_access_token_here"
}
```

### Application Endpoints

#### List Applications
```http
GET /applications/
```

**Query Parameters:**
- `status` (optional): Filter by application status
- `search` (optional): Search by company name

**Examples:**
```
GET /applications/?status=Applied
GET /applications/?search=Google
GET /applications/?status=Interview&search=Microsoft
```

**Response (200):**
```json
[
  {
    "id": 1,
    "company_name": "Google",
    "role": "Frontend Developer",
    "status": "Applied",
    "applied_date": "2024-01-15",
    "notes": "Applied through company website",
    "created_at": "2024-01-15T10:30:00Z",
    "updated_at": "2024-01-15T10:30:00Z"
  }
]
```

#### Create Application
```http
POST /applications/
```

**Request Body:**
```json
{
  "company_name": "Microsoft",
  "role": "Software Engineer",
  "status": "Applied",
  "applied_date": "2024-01-20",
  "notes": "Referred by current employee"
}
```

**Response (201):**
```json
{
  "id": 2,
  "company_name": "Microsoft",
  "role": "Software Engineer",
  "status": "Applied",
  "applied_date": "2024-01-20",
  "notes": "Referred by current employee",
  "created_at": "2024-01-20T14:30:00Z",
  "updated_at": "2024-01-20T14:30:00Z"
}
```

#### Get Application Details
```http
GET /applications/{id}/
```

**Response (200):**
```json
{
  "id": 1,
  "company_name": "Google",
  "role": "Frontend Developer",
  "status": "Interview",
  "applied_date": "2024-01-15",
  "notes": "Phone interview scheduled for next week",
  "created_at": "2024-01-15T10:30:00Z",
  "updated_at": "2024-01-18T09:15:00Z"
}
```

#### Update Application
```http
PUT /applications/{id}/
```

**Request Body:**
```json
{
  "company_name": "Google",
  "role": "Frontend Developer",
  "status": "Interview",
  "applied_date": "2024-01-15",
  "notes": "Phone interview scheduled for next week"
}
```

**Response (200):**
```json
{
  "id": 1,
  "company_name": "Google",
  "role": "Frontend Developer",
  "status": "Interview",
  "applied_date": "2024-01-15",
  "notes": "Phone interview scheduled for next week",
  "created_at": "2024-01-15T10:30:00Z",
  "updated_at": "2024-01-18T09:15:00Z"
}
```

#### Delete Application
```http
DELETE /applications/{id}/
```

**Response (204):** No content

#### Get Dashboard Statistics
```http
GET /applications/dashboard/stats/
```

**Response (200):**
```json
{
  "total_applications": 15,
  "status_counts": {
    "Applied": 8,
    "Online Assessment": 3,
    "Interview": 2,
    "Rejected": 1,
    "Offer": 1
  },
  "interview_count": 2,
  "offer_count": 1,
  "rejected_count": 1
}
```

#### Get Application Choices
```http
GET /applications/choices/
```

**Response (200):**
```json
{
  "status_choices": [
    ["Applied", "Applied"],
    ["Online Assessment", "Online Assessment"],
    ["Interview", "Interview"],
    ["Rejected", "Rejected"],
    ["Offer", "Offer"]
  ]
}
```

## Status Options

Applications can have one of the following statuses:

- `Applied` - Application submitted
- `Online Assessment` - Technical assessment required
- `Interview` - Interview scheduled
- `Rejected` - Application rejected
- `Offer` - Job offer received

## Error Responses

All endpoints return appropriate HTTP status codes and error messages:

### Validation Error (400)
```json
{
  "field_name": ["Error message for this field"]
}
```

### Authentication Error (401)
```json
{
  "detail": "Authentication credentials were not provided."
}
```

### Not Found (404)
```json
{
  "detail": "Not found."
}
```

### Permission Denied (403)
```json
{
  "detail": "You do not have permission to perform this action."
}
```

### Server Error (500)
```json
{
  "detail": "Internal server error."
}
```

## Rate Limiting

Currently no rate limiting is implemented, but in production:

- Authentication endpoints: 10 requests per minute
- Application endpoints: 100 requests per minute

## Pagination

Application list endpoint supports pagination (not yet implemented, planned for future):

```
GET /applications/?page=1&page_size=20
```

## CORS

The API supports CORS for the following origins:
- `http://localhost:3000`
- `http://127.0.0.1:3000`

## Testing

You can test the API using:

1. **Postman** - Import the collection
2. **curl** - Command line examples:
   ```bash
   curl -X POST http://localhost:8000/api/auth/login/ \
     -H "Content-Type: application/json" \
     -d '{"email":"user@example.com","password":"password123"}'
   ```
3. **Frontend application** - Built-in interface

## Development Notes

- Database is SQLite for development
- JWT tokens expire after 1 hour
- Refresh tokens expire after 1 day
- All timestamps are in UTC
- User can only access their own applications
