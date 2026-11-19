# smart-campus-mcp
Smart campus is a mcp server which has 2 tools, 2 resources and 2 prompts

## Campus sample database

The project includes a persistent SQLite database at `data/campus.db` with
sample buildings, rooms (including availability and amenities), and campus
events. Events are seeded for the next few days when the database is first
created.

To create or initialize the database, run from the project root:

```bash
python -m app.database
```

Initialization is safe to repeat: it creates missing tables and indexes, and
adds sample records only when the database has no campus records. The
`initialize_database()` function in `app/database.py` can also be used from
the application code. The database uses SQLite and does not require an
additional Python package.
