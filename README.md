# Panther Parking

COMP 3322 Software Engineering, Fall 2026. 
Team: **PANTHERCODERS**

| Member | GitHub username | Story I own |
| --- | ---| ---|
| Zakavion Shepard (TEAM LEADER)| zshepard2| Story 2 and Story 6 |
| | | |
| | | |
| | | |
| | | |

## Set up your team repo (week 0, one member does steps 1-3)

1. On the starter template page, click **Use this template -> Create a new repository**.
   Do **not** fork. Name it `panther-parking-<team-name>`, set it to **Public**.
2. **Settings -> Collaborators**: add your teammates and the instructor.
3. **Settings -> Branches -> Add rule** for `main`:
   - Require a pull request before merging, with **1 approval**
   - Require status checks to pass: **`test`** (it appears after CI has run once)
   - Do not allow bypassing the above settings (applies to admins too)
4. **Everyone**: clone, branch, add your row to the team table above, open a PR,
   get it reviewed, merge. That is your first PR.

Then enter the four required stories as Issues using the *User story* template.

Submit the repo link on Canvas.

## Run it locally

Requires Python 3.12+ and git.

```bash
git clone <your repo URL>
cd <repo folder>
python -m venv .venv
# Windows:  .venv\Scripts\activate
# Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
flask --app app init-db      # creates the database with sample lots
flask --app app run --debug  # open http://127.0.0.1:5000
```

Run the tests:

```bash
pytest -v
```

GitHub Actions runs the same tests on every push and pull request.

## Where things go

```
app/
  routes/        HTTP only: read the request, call a service, render a page
  services/      business rules (no SQL, no Flask request objects)
  repositories/  all SQL lives here
  templates/     HTML pages
  schema.sql     database tables
tests/           one test per acceptance criterion
docs/            architecture reference + your change-request note
.github/         CI workflow, PR template, user-story issue template
```

Read `docs/architecture.md` before adding code. The starter has two worked examples that follow the rules:
**Story #1** (register/log in) and **Story #5** (lot status). Copy their pattern: each has a route, a service, a repository and a test file whose tests are named after acceptance criteria.

## How we work

1. Pick an issue from the board and assign yourself.
2. Make a branch named for it: `git checkout -b 12-issue-citation`
3. Write the test(s) for the acceptance criteria, then the code. Commit small and often.
4. Push and open a pull request. Fill in the template, including the AI-use line.
5. A teammate reviews. Fix what they find. Merge when CI is green.
6. Nobody pushes to `main` directly.

## New to Flask?

The official tutorial builds an app with the same structure as this one in about two hours:
https://flask.palletsprojects.com/en/stable/tutorial/

Project Overview

Panther Parking is a web-based parking management application developed for COMP 3322 Software Engineering at Prairie View A&M University.

Individual Contributions

Zakavion Shepard – Team Leader

Story 2 – Vehicle Registration

Register and display vehicles.
Validate license plates.
Prevent duplicate registrations.
Require user authentication.
Story 6 – Manage Parking Lots

Create and update parking lots.
Manage parking capacity and occupancy.
Prevent duplicate parking lot names.
Restrict management access to administrators.
Technologies Used

Python
Flask
SQLite
HTML and CSS
Git and GitHub
pytest
GitHub Actions
Testing Results

Test Category

Results

User Authentication

4/4 Passed

Parking Lot Availability

4/4 Passed

Vehicle Registration

4/4 Passed

Parking Lot Management

4/4 Passed

Total

16/16 Passed

Manual browser testing was also completed successfully.

Pull Requests

PR #2 – Vehicle Registration
PR #4 – Manage Parking Lots
Both pull requests received instructor approval to proceed, passed GitHub checks, and were merged into the main branch.

AI Usage

Claude and ChatGPT assisted with code generation, debugging, automated testing, and documentation. I implemented the changes locally, executed tests, verified functionality in the browser, and managed the GitHub workflow.

Project Status

Stories 2 and 6 are implemented, tested, and merged into the main branch. All 16 automated tests passed. Both features are ready for classroom demonstration.



## Latest Project Update - November 30, 2026

### Completed User Stories

- Story 2: Vehicle Registration
- Story 3: Apply for Parking Permits
- Story 4: Approve or Reject Parking Permits
- Story 6: Manage Parking Lots

### Updated Automated Testing Results

| Feature | Tests Passed |
|---|---|
| Authentication | 4/4 |
| Parking Availability | 4/4 |
| Vehicle Registration | 4/4 |
| Permit Applications | 5/5 |
| Permit Approval | 5/5 |
| Parking Lot Management | 4/4 |
| Total | 26/26 |

All 26 automated tests passed locally.

### Manual Testing

Successfully demonstrated vehicle registration, permit submission, administrator approval, and the updated permit status in the student account.

### Pull Requests

- PR #2: Vehicle Registration
- PR #4: Manage Parking Lots
- PR #7: Apply for Parking Permits
- PR #9: Approve Parking Permits

### Current Status

All four required user stories are implemented and tested. Story 4 is awaiting instructor approval. The change request is awaiting clarification from the instructor.

### AI Disclosure

ChatGPT assisted with implementation, automated tests, debugging, and documentation for Stories 3 and 4. I executed the commands and verified the results locally.

