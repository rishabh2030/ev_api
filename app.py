from flask import Flask
from mongoengine import connect
from flask_cors import CORS
from routes import api_v1
from config import get_config

# Get configuration based on environment
config_class = get_config()

app = Flask(__name__)

# Apply configuration
app.config.from_object(config_class)

# CORS configuration based on environment
if config_class.CORS_ORIGINS == '*':
    CORS(app)  # Allow all origins
else:
    CORS(app, origins=config_class.CORS_ORIGINS.split(','))

# MongoDB connection with environment variables
connect(**config_class.get_mongodb_config())

# 🔹 if using Atlas, replace with:
# connect(db="ev", host="mongodb+srv://<username>:<password>@cluster0.mongodb.net/ev")

# Register the blueprint with the app
app.register_blueprint(api_v1)

if __name__ == "__main__":
    # Allow access from any host (0.0.0.0) and any port
    # Use environment variables for flexible configuration
    app.run(
        host=app.config['HOST'], 
        port=app.config['PORT'], 
        debug=app.config['DEBUG']
    )
