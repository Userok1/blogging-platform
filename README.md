**Blogging Platform API**

The basic crud api with database

**Usage**

Clone the project via:
```console
git clone https://github.com/Userok1/blogging-platform.git
```
Install dependencies via pip like:
```console
pip install requirements.txt
```
To run the application on local server type:
```console
uvicorn app.main:fastapi_app --reload
```
You can use curl to send requests for example:
```console
curl http://localhost:8000/posts/
```
You should create .env file and put there your database url address to connect to it, for example on Windows:
```console
echo POSTGRESQL_URL="your_postgresql_url" >> .env
```
insert your address instead of "your_postgresql_url" (double quotes should remain)
