# **Final Project: Develop an Advanced Feature and Finalize the Application**

**Author:** Nandan Kumar
**Course:** IS601 – Python for Web API Development

---

## **Introduction**

This Final Project represents the complete and polished version of a secure, data-driven web application built using modern Python web development practices. The application is designed using **FastAPI** for backend services and **SQLAlchemy** for database interaction, with a strong emphasis on **security, correctness, testing, and deployment automation**.

The system allows users to securely register and authenticate, perform a wide range of calculations, manage their calculation history using full **BREAD (Browse, Read, Edit, Add, Delete)** functionality, and view summarized reports of their activity. All data is strictly scoped to the authenticated user, ensuring privacy and security.

Beyond core functionality, this project demonstrates how a real-world application is engineered end-to-end. Every feature is implemented consistently across the backend API, database layer, frontend UI, automated testing, Docker containers, and GitHub Actions CI/CD workflows. The final result is a production-ready application that reflects professional software engineering standards.

---

## **Key Features**

The application includes the following major capabilities:

* Secure JWT-based authentication
* User-scoped database access
* Full BREAD functionality for calculations
* Advanced calculation operations
* Calculation history tracking
* Usage reporting and summaries
* Server-rendered frontend UI
* Unit, integration, and end-to-end testing
* Dockerized deployment
* Automated CI/CD pipeline
* Security scanning with Trivy

---

## **Advanced Application Features**

### **Advanced Calculation Operations**

In addition to standard arithmetic operations, the application supports advanced calculation types commonly used in real systems:

| Operation  | Description                         |
| ---------- | ----------------------------------- |
| Power      | Raises a number to a given exponent |
| Modulus    | Computes the remainder of division  |
| Percentage | Calculates `(a / b) * 100`          |

These operations are implemented using a **factory-based design**, allowing new calculation types to be added easily without modifying existing logic. All inputs are validated using Pydantic schemas, ensuring safe and predictable behavior.

---

### **Reporting and History**

The application includes a reporting feature that summarizes a user’s activity, including:

* Total number of calculations
* Breakdown by calculation type
* Aggregated statistics scoped to the logged-in user

This feature demonstrates real-world database aggregation using SQLAlchemy while maintaining strict access control and security boundaries.

---

## **Project Structure Overview**

| Component             | Purpose                                                           |
| --------------------- | ----------------------------------------------------------------- |
| **app/auth**          | JWT authentication, password hashing, token verification          |
| **app/routers**       | API routes for auth, calculations, reports, UI, and health checks |
| **app/models**        | SQLAlchemy models for users and calculations                      |
| **app/schemas**       | Pydantic schemas for validation and serialization                 |
| **app/operations**    | Core and advanced calculation logic                               |
| **app/factory**       | Polymorphic calculation factory                                   |
| **templates/**        | HTML templates for frontend UI                                    |
| **static/**           | CSS and JavaScript assets                                         |
| **tests/unit**        | Unit tests for logic and validation                               |
| **tests/integration** | Database and API integration tests                                |
| **tests/e2e**         | Playwright end-to-end UI tests                                    |
| **Docker / CI-CD**    | Containerization and deployment automation                        |

---

## **Frontend User Interface**

The frontend is built using server-rendered HTML templates and integrates seamlessly with the backend APIs.

### **Available Pages**

```
templates/
├── base.html
├── layout.html
├── index.html
├── login.html
├── register.html
├── dashboard.html
└── logout.html
```

### **Frontend Capabilities**

* Secure login and registration
* Auth-protected dashboard
* Create advanced calculations
* View and manage calculation history
* Edit and delete calculations
* View usage reports
* Client-side numeric validation
* Consistent error handling
* Automatic UI updates after actions

---

## **API Endpoints**

### **Calculation Endpoints (BREAD)**

| Operation | Endpoint                    |
| --------- | --------------------------- |
| Browse    | `GET /calculations`         |
| Read      | `GET /calculations/{id}`    |
| Add       | `POST /calculations`        |
| Edit      | `PUT /calculations/{id}`    |
| Delete    | `DELETE /calculations/{id}` |

All endpoints:

* Require JWT authentication
* Operate only on the user’s own data
* Enforce strict input validation

---

## **Running the Application**

### **Using Docker (Recommended)**

```bash
docker compose up --build
```

**Access Points**

* Application → [http://localhost:8000](http://localhost:8000)
* API Docs → [http://localhost:8000/docs](http://localhost:8000/docs)
* pgAdmin → [http://localhost:5050](http://localhost:5050)

Stop services:

```bash
docker compose down
```

---

### **Running Locally**

```bash
git clone https://github.com/nandanksingh/IS601_Final_Project
cd IS601_Final_Project
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Ensure PostgreSQL is running or update the `DATABASE_URL` environment variable.

---

## **Testing Strategy**

The project uses a layered testing approach to ensure reliability and correctness.

### **Unit Tests**

* Calculation logic
* Validation rules
* Reporting aggregation

### **Integration Tests**

* API routes
* Database persistence
* Authentication behavior

### **End-to-End (E2E) Tests**

Using **Playwright**, E2E tests validate:

* Registration and login flows
* Auth-protected dashboard access
* Full BREAD lifecycle
* Error handling scenarios
* Frontend-backend interaction

**Final Test Results**

* 170+ tests passing
* Over 96% code coverage
* Zero failing CI checks

---

## **CI/CD Pipeline**

The GitHub Actions pipeline fully automates quality assurance and deployment:

1. Installs dependencies
2. Starts PostgreSQL service
3. Runs unit and integration tests
4. Enforces minimum coverage threshold
5. Builds Docker images
6. Runs Trivy vulnerability scans
7. Pushes images to Docker Hub

### **Docker Image**

```
nandanksingh/is601-final-project:fp-img
```

Docker Hub:
[https://hub.docker.com/r/nandanksingh/is601-final-project](https://hub.docker.com/r/nandanksingh/is601-final-project)

---

## **Challenges Faced and Solutions**

| Challenge               | Root Cause              | Resolution                            |
| ----------------------- | ----------------------- | ------------------------------------- |
| Calculation edge cases  | Inconsistent formulas   | Centralized logic via factory         |
| Database startup issues | Service race conditions | Health checks and wait loops          |
| E2E test flakiness      | UI timing               | Explicit waits and selectors          |
| Authentication errors   | Token mismatches        | Unified JWT dependency                |
| CI failures             | Env inconsistencies     | Aligned local, Docker, and CI configs |
| Large image size        | Excess build context    | Optimized Dockerfile                  |

---

## **Reflection**

Developing this project significantly deepened my understanding of how full-stack applications are designed and maintained in real-world environments. Rather than focusing on isolated features, I had to think holistically about how backend logic, database models, frontend UI, automated tests, and deployment pipelines interact.

One of the most valuable lessons was learning how small inconsistencies can ripple across the system. A minor validation mismatch or schema change could break frontend behavior, integration tests, or CI pipelines. Addressing these issues taught me the importance of strong contracts between components and disciplined testing.

Testing, particularly end-to-end testing, changed how I approached development. Playwright tests revealed real user interaction problems that backend tests alone could not expose. This helped me better understand usability, timing issues, and realistic workflows.

Working with Docker and CI/CD pipelines also strengthened my DevOps skills. Managing database readiness, environment variables, and security scanning showed me how professional teams ensure reliability before deployment. Overall, this project greatly increased my confidence in building secure, maintainable, and production-ready web applications.

---

## **Conclusion**

This Final Project demonstrates a complete, professional web application built using modern Python technologies and industry best practices. It integrates secure authentication, advanced business logic, database persistence, frontend interaction, automated testing, containerization, and CI/CD automation into a cohesive system.

The project not only satisfies functional requirements but also reflects thoughtful design, strong security practices, and disciplined engineering workflows. Through this experience, I gained practical insight into how real-world applications are built, tested, and deployed, making this project a strong foundation for future work in backend, full-stack, and DevOps-focused roles.

---