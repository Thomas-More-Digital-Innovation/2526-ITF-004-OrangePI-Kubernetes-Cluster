## Running the Frontend

The frontend is a single-page application built with HTML, CSS, and jQuery. It is served by a lightweight Nginx container.

To run the frontend, you need to have Docker installed.

1.  **Build the Docker image:**

    ```bash
    docker build -t flask-crud-frontend -f frontend/Dockerfile .
    ```

2.  **Run the Docker container:**

    ```bash
    docker run -d -p 8080:80 -e BACKEND_URL="http://<your-backend-ip>:5000/entries" --name flask-crud-frontend flask-crud-frontend
    ```

    Replace `<your-backend-ip>` with the IP address of your backend. If you are running the backend locally, you can use `host.docker.internal` on Docker for Desktop or your local IP address.

    You can then access the frontend at `http://localhost:8080`.
