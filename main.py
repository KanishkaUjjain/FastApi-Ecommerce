from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel
import uvicorn



app = FastAPI()


@app.get('/blog')
def index(limit=10, published: bool =True, sort: Optional[str] =None):
    return {'data': "Blog list"}


@app.get('/blog/{id}')
def show(id: int):
    return {"BLOG ID": id}

class BLog(BaseModel):
    title: str
    body: str
    published: Optional[bool]
    

@app.post('/blog')
def create_blog(blog: BLog):
    return f'Blog id created with {blog.title}'


# if __name__=="__main__":
#     uvicorn.run(app, host="127.0.0.1", port=9000)
