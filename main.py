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

# vunerable because  tell uvicorn server user enar a path , remove path uvicorn sever block slashes
@app.get("/uploads/{file_name:path}")
async def send_file(file_name: str):
    if not os.path.isfile(f"uploads/{file_name}"):
        raise HTTPException(status_code=404, detail=f"file :{file_name} is not found")
    return FileResponse(path=f"uploads/{file_name}")
    #return templates.get_template()

# try user send json method