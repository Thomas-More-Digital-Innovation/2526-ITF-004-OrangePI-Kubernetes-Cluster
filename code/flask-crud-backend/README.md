# Example Python Flask Crud

Simple example python flask crud app for sqlite.
 
### Local Installation

```bash
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
flask db upgrade
python crudapp.py
```

### Docker Deployment (Recommended)

The easiest way to run the application with a persistent SQLite database is using Docker Compose:

```bash
docker-compose up --build
```

The app will be available at `http://localhost:5001`.
The database is stored in a persistent volume named `flask_data` and mapped to `/app/data` inside the container.

### Testing

To run the automated tests:

```bash
export PYTHONPATH=$PYTHONPATH:.
pytest tests/test_api.py
```

Tests use an in-memory SQLite database, so they are fast and don't require any setup.