# Audio_to_text

Small Django project to upload audio and transcribe to text using SpeechRecognition and pydub.

## What this project does

- Provides a simple web UI (template: `template/home.html`) where you can upload an audio file.
- Uploaded files are stored via the `App` app model `AudioFile` (see `App/models.py`).
- The view at `App/views.py` converts uploaded audio to WAV (if necessary) using `pydub`, then uses `speech_recognition` to transcribe audio to text and returns the transcript to the template.

## Quick project layout

- `manage.py` – Django management entrypoint
- `Audio_to_text/` – Django project settings and urls
- `App/` – main app containing models, views, urls, migrations
  - `App/views.py` – handles file upload, conversion and transcription
- `media/` – uploaded media (audio files)
- `template/home.html` – basic upload UI
- `db.sqlite3` – local SQLite database (created after migrations)

## Dependencies

This project uses (at minimum):

- Python 3.8+ (adjust for your environment)
- Django (recommended: 3.2+ or whichever version you used to create the project)
- pydub
- speechrecognition
- (optional) ffmpeg or avlib installed on the system for `pydub` to convert files

You can create a minimal `requirements.txt` like:

```
Django>=3.2
pydub
SpeechRecognition
```

And install with:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Note: On Windows you need a working ffmpeg installation available on `PATH` for `pydub` to convert audio formats. Download ffmpeg from https://ffmpeg.org/ and add its `bin` folder to your PATH.

## Setup & run

1. Create and activate a virtual environment (example above).
2. Install dependencies.
3. Apply migrations:

```powershell
python manage.py migrate
```

4. Start the development server:

```powershell
python manage.py runserver
```

5. Open `http://127.0.0.1:8000/` and use the upload form on the homepage.

## How the transcription flow works (from `App/views.py`)

- The view expects a POST with a file input named `audio`.
- It saves the uploaded file to the `AudioFile` model (field `file`).
- If the file is not already WAV, it uses `pydub.AudioSegment.from_file()` and `export(..., format="wav")` to create a WAV file.
- It uses `speech_recognition.Recognizer()` with `sr.AudioFile(wav_path)` to read and transcribe the audio via `recognize_google()`.
- If transcription fails, it falls back to helpful messages for `UnknownValueError` and `RequestError`.
- If a converted WAV file was created, the view removes it to avoid leaving temporary files behind.

## Common issues & troubleshooting

- ffmpeg not found / pydub conversion errors:
  - Install ffmpeg for your OS and add it to PATH.
  - Verify `ffmpeg` runs from your shell.

- Permission / path errors saving uploaded files:
  - Ensure `MEDIA_ROOT` in `Audio_to_text/settings.py` points to the `media/` folder and this folder is writable.

- Speech recognition gives `RequestError`:
  - This means the Google Web Speech API couldn't be reached. Check network access.

- Speech recognition `UnknownValueError` (no transcribe):
  - Audio may be too noisy or too short.

- If you see name or import errors in `App/views.py`:
  - Check that `AudioFile` is imported from `App.models` (it is in this project: `from .models import AudioFile`).
  - Confirm there is a form field named `audio` in `template/home.html`.
  - If `obj.file.path` fails, ensure your storage backend provides a `path` attribute (default FileField on local storage does).

## Tests & checks

Run Django system checks:

```powershell
python manage.py check
```

Run migrations and then runserver as shown above. If you run into a traceback, copy the full trace and paste it into an issue or message — that makes debugging much faster.

## Next steps / improvements

- Add unit tests for the `home` view (simulate file upload and assert the returned context).
- Add form validation and file size/type checks.
- Add progress / async transcription for large files.
- Optionally support other recognizers or a local speech model to avoid reliance on the Google Web Speech API.

---

If you'd like, I can also:

- Create a `requirements.txt` for you.
- Add a minimal test that uploads a small WAV and asserts the view returns a context `text` string.
- Fix or inspect a specific error traceback you have — paste the full traceback and I'll pinpoint the cause.
