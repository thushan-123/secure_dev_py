import os.path

import templates
from fastapi import FastAPI, File, UploadFile, HTTPException
from starlette.responses import FileResponse
from starlette.templating import Jinja2Templates

app = FastAPI()
#templates = Jinja2Templates(directory="templates")

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    try:
        contents = file.file.read()
        with open(f"uploads/{file.filename}", 'wb') as f:
            f.write(contents)

    except Exception:
        raise HTTPException(status_code=500, detail="internal server err")
    finally:
        file.file.close()
        return {"message": "file upload successfully" , "file_name": file.filename}

