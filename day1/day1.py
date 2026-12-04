#Synchronous Execution and Asynchronous Execution
#Sync -->functions waits for an operation to finish
#Async -->can suspend while waiting for an awaitable operation
'''import time
def task(name):
    """To illustrate basic execution"""
    time.sleep(2)
    print(name,"Completed")
task("Order for Yashu:")
task("Order for Ramya:")
task("Order for Akhil:")'''
#Concurrent mechanism
'''import asyncio
async def task(name):
    await asyncio.sleep(2)
    print(name,"Completed")

async def main():
    await asyncio.gather(task("Order : A"),
                         task("Order : B"))
asyncio.run(main())'''
#Use async def with non-blocking,awaiting libraries.. --> FASTAPI
#FASTAPI runs ordinary route functions,in a thread pool..
#Pydantic -->Python data validation and serialization library

from fastapi import FastAPI
import uvicorn
#create an object
app = FastAPI(title="Welcome to yasaswini")
@app.get('/')
def home():
    return {"message":"Welcome to the journey of FastAPI",
             "batch":"PFS-VSP-006",
             "names":["yashu","pravalli","dileep","manoj"]}
    #return "Welcome to the Journey of FASTAPI"
if __name__ == "__main__":
    uvicorn.run(app,port=8002)