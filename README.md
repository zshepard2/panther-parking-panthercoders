# Panther Parking System

**Prairie View A&M University | COMP 3322 – Software Engineering | Fall 2026**

## Project Overview

Panther Parking is a full-stack campus parking management web application developed to simplify vehicle registration, parking permit applications, parking availability, and administrative parking operations.

The system provides separate student and administrator interfaces with role-based functionality.

## Application Features

- User registration and authentication
- Student parking dashboard
- Administrator dashboard
- Vehicle registration and license plate validation
- Parking permit applications
- Administrative permit approval and rejection
- Parking lot availability and occupancy tracking
- Parking lot capacity management
- Role-based access restrictions

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- Git and GitHub
- Pytest
- GitHub Actions

## Individual Contributions

**Zakavion Shepard – Project Team Leader**

### Story 2 – Vehicle Registration

- Implemented vehicle registration and display functionality.
- Validated license plate information.
- Prevented duplicate vehicle registrations.
- Required user authentication for vehicle registration.

### Story 6 – Manage Parking Lots

- Implemented parking lot creation and update functionality.
- Managed parking lot capacity and occupancy.
- Prevented duplicate parking lot names.
- Restricted parking management functionality to administrators.

### Additional Responsibilities

- Contributed to parking permit application and approval functionality.
- Managed GitHub branches, pull requests, and version control.
- Contributed to application testing, debugging, and technical documentation.
- Coordinated project development and the final presentation.

## Application Architecture

The application follows a layered software architecture that separates HTTP requests, business logic, database operations, and presentation.

```text
app/
├── routes/          HTTP request handling
├── services/        Business logic
├── repositories/    Database operations
├── templates/       HTML interfaces
└── schema.sql       Database schema

tests/               Automated software tests
docs/                Project documentation
.github/             CI workflows and templates
requirements.txt     Python dependencies
pytest.ini           Testing configuration
```

Additional architecture documentation is available in `docs/architecture.md`.

## Installation and Setup

### Requirements

- Python 3.12 or later
- Git

### Clone the Repository

```bash
git clone https://github.com/zshepard2/panther-parking-panthercoders.git
cd panther-parking-panthercoders
python -m venv .venv
```

### Activate the Virtual Environment

Windows:

```bash
.venv\Scripts\activate
```

macOS or Linux:

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Initialize the Database

```bash
flask --app app init-db
```

### Run the Application

```bash
flask --app app run --debug
```

Open `http://127.0.0.1:5000` in your browser for local development.

## Automated Software Testing

The application utilizes Pytest for automated testing and GitHub Actions for continuous integration.

Run the test suite:

```bash
pytest -v
```

### Test Results

| Feature | Tests Passed |
|---|---|
| User Authentication | 4/4 |
| Parking Lot Availability | 4/4 |
| Vehicle Registration | 4/4 |
| Permit Applications | 5/5 |
| Permit Approval | 5/5 |
| Parking Lot Management | 4/4 |
| **Total** | **26/26** |

**All 26 automated tests passed locally during the documented project testing.**

## Manual Testing

Successfully demonstrated:

- Vehicle registration
- Parking permit submission
- Administrator permit approval
- Updated permit status in the student account

## Development Workflow

- GitHub issue tracking
- Feature branch development
- Acceptance criteria testing
- Pull request management
- Code reviews
- Continuous integration
- Technical documentation

## Pull Requests

- [PR #2 – Vehicle Registration](https://github.com/zshepard2/panther-parking-panthercoders/pull/2)
- [PR #4 – Manage Parking Lots](https://github.com/zshepard2/panther-parking-panthercoders/pull/4)
- [PR #7 – Apply for Parking Permits](https://github.com/zshepard2/panther-parking-panthercoders/pull/7)
- [PR #9 – Approve Parking Permits](https://github.com/zshepard2/panther-parking-panthercoders/pull/9)

## Technical Skills Demonstrated

- Full-stack software development
- Relational database integration
- User authentication and authorization
- Input validation
- Layered application architecture
- Automated software testing
- Debugging and problem-solving
- Version control
- Continuous integration
- Project leadership

## Project Status

As of the November 30, 2026 project update, all four required user stories were implemented and tested successfully. Story 4 was awaiting instructor approval, and the change request was awaiting instructor clarification.

## AI Disclosure

Claude and ChatGPT assisted with code generation, implementation, debugging, automated testing, and documentation, including work on Stories 3 and 4.

I implemented changes locally, executed commands and tests, verified application functionality, and managed the GitHub development workflow.

## Academic Information

| Category | Details |
|---|---|
| University | Prairie View A&M University |
| Course | COMP 3322 – Software Engineering |
| Semester | Fall 2026 |
| Team | PantherCoders |
| Project Team Leader | Zakavion Shepard |

## Project Team Leader

**Zakavion Shepard**

Computer Science | Cybersecurity Minor | Class of 2028

Aspiring Software and Embedded Systems Engineer

[GitHub Profile](https://github.com/zshepard2)
