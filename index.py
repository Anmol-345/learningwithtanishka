from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, RedirectResponse, HTMLResponse

import json

import uvicorn

app = FastAPI()

@app.get("/hello")
async def root():
    return FileResponse("index.html")

@app.get("/chichi")
async def chi():
    return FileResponse("chichi.html")

@app.get("/data", response_class=HTMLResponse)
async def data():
    with open("data.json","r") as e:
        data = json.load(e)
        htmlData = ""
        for i in data:
            htmlData+=f"<li>{i["name"]} : {i["age"]} yrs old</li>"

    return f'''
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Chi Chi</title>
  </head>
  <body>
    <ul>
    {htmlData}
    </ul>
  </body>
</html>
'''

@app.post("/submit")
async def submit(request: Request):
    data = dict(await request.form())
    print("Received data:", data)

    if data["name"] == "Shiva":
        return RedirectResponse(url="/chichi",status_code=303)

    else:
        return RedirectResponse(url="/hello",status_code=303)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=3000)