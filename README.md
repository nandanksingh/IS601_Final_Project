## **Assignment 14 – Complete BREAD Functionality for Calculations**

**Author:** Nandan Kumar

---

## **Introduction**

---

Assignment 14 represents the final and most comprehensive stage of this course project. Building on the authentication system, frontend integration, and testing framework established earlier, this assignment focuses on implementing full **BREAD (Browse, Read, Edit, Add, Delete)** functionality for calculations in a secure, testable, and production-ready manner.

The goal of this module was not only to add calculation features, but to ensure that these features behave correctly across the **backend APIs**, **frontend UI**, **database layer**, **automated testing**, and **CI/CD pipeline**. Each calculation is user-specific, protected by JWT authentication, validated using Pydantic schemas, persisted in PostgreSQL, and verified through unit, integration, and Playwright end-to-end tests.

By the end of this assignment, the application functions as a complete full-stack system where users can safely manage their own calculations, interact through a clean UI, and rely on automated pipelines to test and deploy changes reliably.

---

## **Project Structure Overview**

| Component             | Purpose                                          |
| --------------------- | ------------------------------------------------ |
| **app/auth**          | JWT authentication, token validation             |
| **app/routers**       | Auth routes, calculation BREAD routes, UI routes |
| **app/models**        | SQLAlchemy user and calculation models           |
| **app/schemas**       | Pydantic validation for users and calculations   |
| **templates/**        | HTML templates for UI                            |
| **static/**           | CSS and JavaScript for client-side behavior      |
| **tests/unit**        | Unit tests for core logic                        |
| **tests/integration** | Database and API integration tests               |
| **tests/e2e**         | Playwright end-to-end UI tests                   |
| **Docker / CI-CD**    | Containerization and automation                  |

---

## **HTML Templates**

```
templates/
├── base.html
├── layout.html
├── index.html
├── login.html
├── register.html
└── dashboard.html
```

---

## **E2E Test Structure**

```
tests/e2e/
├── __init__.py
├── conftest.py
├── test_auth_e2e.py
├── test_login.py
├── test_register.py
└── test_calculations_e2e.py
```

Each E2E test simulates real user behavior and validates frontend-backend integration.

---

## **Running the Application with Docker**

```bash
docker compose up --build
```

### **Access Points**

* Home → [http://localhost:8000](http://localhost:8000)
* Login → [http://localhost:8000/login](http://localhost:8000/login)
* Register → [http://localhost:8000/register](http://localhost:8000/register)
* Dashboard → [http://localhost:8000/dashboard](http://localhost:8000/dashboard)
* Swagger API Docs → [http://localhost:8000/docs](http://localhost:8000/docs)

Stop containers:

```bash
docker compose down
```

---

## **Running Without Docker (Local Mode)**

```bash
git clone https://github.com/nandanksingh/IS601_Assignment14
cd IS601_Assignment14
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Ensure PostgreSQL is running locally or update `DATABASE_URL` in the environment.

---

## **BREAD Calculation Endpoints**

| Operation | Endpoint                    |
| --------- | --------------------------- |
| Browse    | GET `/calculations`         |
| Read      | GET `/calculations/{id}`    |
| Add       | POST `/calculations`        |
| Edit      | PUT `/calculations/{id}`    |
| Delete    | DELETE `/calculations/{id}` |

All endpoints:

* Require JWT authentication
* Operate only on the logged-in user’s records
* Validate inputs using Pydantic schemas

---

## **Front-End Calculation Features**

* Create new calculations from dashboard
* View calculation history
* Edit existing calculations
* Delete calculations safely
* Client-side numeric validation
* Unified error message handling
* Automatic UI refresh after updates

---

## **Testing**

### **Unit & Integration Tests**

```bash
pytest -m "not e2e" --cov=app -v
```

### **Playwright End-to-End Tests**

```bash
pytest -m e2e
```

E2E tests verify:

* Registration and login flows
* Auth-protected dashboard access
* Full BREAD lifecycle
* Invalid input handling
* Unauthorized access prevention

---

## **CI/CD Pipeline**

The GitHub Actions pipeline automatically:

1. Installs dependencies
2. Spins up PostgreSQL
3. Runs unit and integration tests
4. Enforces ≥90% coverage
5. Builds Docker images
6. Runs Trivy security scans
7. Pushes images to Docker Hub

**Docker Image**

```
nandanksingh/module14-bread-calculations:img-m14
```

Docker Hub:
[https://hub.docker.com/r/nandanksingh/module14-bread-calculations](https://hub.docker.com/r/nandanksingh/module14-bread-calculations)

---

## **Common Issues Faced & How They Were Solved**

| Issue                    | Cause                       | Solution                             |
| ------------------------ | --------------------------- | ------------------------------------ |
| Duplicate error messages | Multiple message containers | Centralized UI message handling      |
| Login/register failures  | Endpoint mismatch           | Normalized frontend & backend routes |
| Playwright flakiness     | Timing issues               | Added explicit waits and selectors   |
| Static files 404         | Incorrect mount             | Verified `/static` mounting          |
| Docker image too large   | Large build context         | Cleaned `.dockerignore`              |
| DB connection errors     | Service startup order       | Added health checks & wait loops     |

---

## **Reflection**

Working on Assignment 14 was a valuable learning experience that helped me understand how real-world applications evolve from individual features into complete systems. Implementing full BREAD functionality required me to think beyond isolated API routes and focus on how data flows consistently between the database, backend logic, frontend UI, and automated tests.

One of the main challenges I faced was maintaining alignment across layers. Small mismatches—such as field names, validation rules, or endpoint paths—could break frontend behavior or cause Playwright tests to fail unexpectedly. I addressed this by carefully tracing requests end to end, reviewing API responses, and ensuring consistent validation logic using Pydantic schemas. Debugging Playwright failures also improved my understanding of real user behavior and timing issues in browser automation.

Another challenge was managing Docker builds and CI/CD reliability. Database readiness, test database creation, and coverage enforcement required careful configuration to avoid flaky pipeline runs. By adding health checks, wait loops, and clear test separation, I was able to create a stable and repeatable pipeline. Overall, this assignment strengthened my confidence in building full-stack applications that are secure, testable, and production-ready.

---

## **Conclusion**

Assignment 14 successfully brought together backend development, frontend interaction, automated testing, containerization, and CI/CD practices into a single cohesive project. Implementing secure BREAD functionality showed how authenticated APIs, databases, and user interfaces must work together reliably. The extensive test coverage and Docker-based deployment reinforced professional development workflows. This final module not only improved my technical skills, but also gave me practical experience in designing, testing, and deploying a complete Python web application.

---
