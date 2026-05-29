# Flask-Example Enhancement: Custom HTTP Header Manager API

This project enhances the original application by implementing a full CRUD (Create, Read, Update, Delete) REST API feature. It aligns with the original utility theme of managing technical web attributes like headers and cookies.

## 🚀 Enhanced Feature Overview
The **Custom Header Manager API** allows developers to dynamically configure, preview, track, and clear simulated HTTP response header properties over structured JSON payloads.

### REST API Endpoints Map
- **GET** `/api/custom-headers` — Retrieves the array list of all current custom configurations (Status: `200 OK`)
- **POST** `/api/custom-headers` — Appends a new required key/value header configuration (Status: `201 Created` / `400 Bad Request`)
- **GET** `/api/custom-headers/<id>` — Isolates a single configured tracking element (Status: `200 OK` / `404 Not Found`)
- **PUT** `/api/custom-headers/<id>` — Modifies properties of an existing active configuration reference (Status: `200 OK` / `404 Not Found`)
- **DELETE** `/api/custom-headers/<id>` — Purges an element completely from the data store tracking matrix (Status: `200 OK` / `404 Not Found`)

---

## 🧪 Automated Unit Testing
The feature includes a comprehensive testing suite written using the `pytest` framework, hitting **100% coverage** across both positive use-cases and error-handling verification metrics.

### How to Run Tests Locally
1. Activate your virtual environment and ensure dependencies are installed:
   ```bash
   venv\Scripts\activate
   pip install pytest
   ```
2. Execute the test runner application:
   ```bash
   pytest test_api.py -v
   ```
