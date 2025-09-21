# EV API - Electric Vehicle Data API

A Flask-based REST API for electric vehicle data analysis and mapping.

## 🚀 Quick Start

### Option 1: Using the Runner Script (Recommended)
```bash
# Development mode (accessible from any host)
python run.py dev

# Production mode
python run.py prod

# Local mode (localhost only)
python run.py local

# Custom configuration
python run.py custom
```

### Option 2: Direct Flask Run
```bash
# Run with default settings (accessible from any host)
python app.py

# Or set environment variables
export FLASK_HOST=0.0.0.0
export FLASK_PORT=5000
export FLASK_DEBUG=True
python app.py
```

## 🔧 Configuration

The application uses environment-sensitive configuration with support for `.env` files.

### Environment Setup

#### Option 1: Automatic Setup (Recommended)
```bash
python setup_env.py
```
This will create a `.env` file with default configuration.

#### Option 2: Manual Setup
Create a `.env` file in the project root with the following variables:

```env
# Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=True
FLASK_HOST=0.0.0.0
FLASK_PORT=5000

# MongoDB Configuration
MONGODB_DB=ev
MONGODB_HOST=mongodb+srv://username:password@cluster.mongodb.net
MONGODB_TLS=True
MONGODB_TLS_ALLOW_INVALID_CERTIFICATES=True

# Security Configuration
SECRET_KEY=your-secret-key-here-change-in-production

# CORS Configuration
CORS_ORIGINS=*

# Application Configuration
APP_NAME=EV API
APP_VERSION=1.0.0
```

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `FLASK_ENV` | Environment (development/production/testing) | `development` |
| `FLASK_DEBUG` | Enable debug mode | `True` |
| `FLASK_HOST` | Host to bind to | `0.0.0.0` |
| `FLASK_PORT` | Port to bind to | `5000` |
| `MONGODB_DB` | Database name | `ev` |
| `MONGODB_HOST` | MongoDB connection string | (see .env) |
| `MONGODB_TLS` | Enable TLS for MongoDB | `True` |
| `MONGODB_TLS_ALLOW_INVALID_CERTIFICATES` | Allow invalid certificates | `True` |
| `SECRET_KEY` | Flask secret key | `dev-secret-key-change-in-production` |
| `CORS_ORIGINS` | CORS origins (* for all) | `*` |
| `APP_NAME` | Application name | `EV API` |
| `APP_VERSION` | Application version | `1.0.0` |

## 🌐 Accessing the API

Once running, your API will be accessible at:
- **Local access**: `http://localhost:5000`
- **Network access**: `http://YOUR_IP:5000` (where YOUR_IP is your machine's IP address)
- **Any host**: `http://0.0.0.0:5000`

## 📡 API Endpoints

All endpoints are prefixed with `/v1`:

- `GET /v1/count` - Total count of vehicles
- `GET /v1/avg-range` - Average electric range
- `GET /v1/cafv-eligible` - CAFV eligibility percentage
- `GET /v1/most-common-make` - Most common vehicle make
- `GET /v1/distinct-utilities` - Number of distinct utilities
- `GET /v1/county-ev-count` - EV count by county
- `GET /v1/electric-vehicle-type` - Distribution by vehicle type
- `GET /v1/top-makes-models` - Top makes and models
- `GET /v1/model-year-trend` - Model year distribution
- `GET /v1/electric-range-distribution` - Range distribution
- `GET /v1/cafv-eligibility-by-county` - CAFV eligibility by county
- `GET /v1/utility-share` - Utility market share
- `GET /v1/map` - Map data with clustering

## 🔒 Security Notes

- The application is configured to accept requests from any host (`0.0.0.0`)
- CORS is enabled for cross-origin requests
- For production deployment, consider:
  - Using a reverse proxy (nginx, Apache)
  - Implementing authentication
  - Setting up SSL/TLS
  - Restricting host access if needed

## 🐛 Troubleshooting

### Flask 403 Forbidden Host Error
This error occurs when Flask blocks requests from unknown hosts. The application is now configured to accept requests from any host by default.

### Connection Issues
- Ensure the MongoDB connection string is correct
- Check that all required packages are installed: `pip install -r requirements.txt`
- Verify the port is not already in use

### Performance
- The map endpoint includes clustering for better performance
- Large datasets are paginated to prevent timeouts
- Consider implementing caching for production use
