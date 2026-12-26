# Selenium search exercise

Search a local sample reading list with Chrome. The browser opens a fresh session, submits a form, waits for the result and exits. No account or third-party website is involved.

Install Chrome and run these commands with Python 3.11. Selenium Manager may download the matching driver on first use.

~~~sh
python -m pip install -r requirements.txt
python main.py moon
python main.py Odyssey --visible
python -m unittest -v
~~~

The default run is headless. Searching for moon returns two titles. The test also covers whitespace and absent titles.

## Try the new behavior

Run python main.py moon odyssey missing to compare three searches in one browser session. Each query starts from a fresh form.
