# Lost-and-found web app (ETSIT-UPM)

Coursework for a web technologies course (TECW): a lost-and-found web app for the ETSIT-UPM school, built in five stages. Each folder is a snapshot of one stage, so you can follow how the project grew. The app and the code comments are in Spanish.

## Stages

| Folder | What it adds | Main tools |
|---|---|---|
| [`p1/`](p1) | Static website: object list, forms and about page | HTML, CSS |
| [`p2/`](p2) | Server-side app with blueprints for objects and users, in-memory data, filtering by place | Flask, Jinja |
| [`p3/`](p3) | Image uploads with extension and size checks, unique file names and thumbnails | Flask, Pillow |
| [`p4/`](p4) | Database models, migrations and seeders; registration, login, hashed passwords and admin/user roles | MySQL, SQLAlchemy, Flask-Migrate |
| [`p5/`](p5) | REST API (`/api/v1`) with validated DTOs, API docs, cached geolocation lookup, logging, tracing instrumentation and an async client | Pydantic, OpenAPI/Swagger, httpx, aiocache, OpenTelemetry |

## Configuration

Secrets are not stored in the code. Stages 3 to 5 read them from environment variables; each of those folders has a `.env.example` listing the ones it needs. The file is a reference and is not loaded automatically, so export the variables in your shell.

| Variable | Stages | Purpose |
|---|---|---|
| `SECRET_KEY` | 3, 4, 5 | Flask session signing key |
| `DATABASE_URL` | 4, 5 | SQLAlchemy connection string |
| `SEED_PASSWORD` | 4, 5 | Password given to the sample users |

Python dependencies are listed in each stage's `requirements.txt`.

## Note

Images and fonts belong to their respective owners.
