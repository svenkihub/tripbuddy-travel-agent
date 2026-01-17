Start Backend
    cd backend
    venv\Scripts\activate
    uvicorn app.main:app --reload
You will see below:
    INFO:     Will watch for changes in these directories: ['D:\\TripBudd\\NewTripBuddy\\travel-agent\\backend']
    INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
    INFO:     Started reloader process [2540] using StatReload
    INFO:     Started server process [23432]
    INFO:     Waiting for application startup.
    INFO:     Application startup complete.
Start Front End
    cd frontend
    npm create vite@latest frontend -- --template react

    To run react app
    npm run dev
You will see below:
    > frontend@0.0.0 dev
    > vite

    VITE v7.3.1  ready in 1057 ms

  ➜  Local:   http://localhost:5173/
  ➜  Network: use --host to expose
  ➜  press h + enter to show help