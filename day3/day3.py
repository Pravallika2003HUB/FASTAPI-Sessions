#Product Search,sorting,Filtering and pagination
#Search by name q=mouse when searching for products named mouse

from fastapi import FastAPI,HTTPException,status,Query
from pydantic import BaseModel,Field
from typing import Annotated,Literal
from itertools import count
app = FastAPI(title="E-Commerce API")

class ProductInput(BaseModel):
    """Products Input"""
    name:str = Field(min_length=2,max_length=100)
    price:float = Field(gt=0)
    stock:int = Field(gt=0)
class Product(ProductInput):
    id:int
products:dict[int,Product] = {}
product_ids = count(1)
@app.get('y')
def home():
    return {"message":"welcome to E-Commerce API"}
@app.get('/products')
def list_products(
    q : Annotated[str | None,Query(min_length=2)]=None,
    max_price : Annotated[float | None.Query(gt=0)]=None,
    in_stock: bool | None = None,
    sort:Literal["price_asc","price_desc"] | None =None,
    page: Annotated[int,Query(gt=0)]=1,
    page_size:Annotated[int,Query(gt=1,le=100)] =10,

):
    result = list(products,values())
    if q is not None:
        search = q,casefold()
        results =[
            product for product in results
            if search in product.name.casefold()
        ]
    if max_price is not None:
        results = [
            product for product in results
            if product.price <= max_price
        ]
    if in_stock is not None:
        results=[
            product for product in results
            if (product.stock >0) ==in_stock
        ]
    if sort is not None:
        results.sort(
            key=lambda product:product.price,
            reverse=sort=="price_desc",

        )
    start = (page=1)*page_size

    return results[start:start +page_size]

@app.get('/products/{product_id}',response_model=product)
def get_products(product_id:int):
    product = products.get(product_id)
    if product is None:
        raise HTTPException(status_code=404,details="Product not found")

    return product
@app.post('/product',response_model=Product,
        status_code=status.HTTP_201_CREATED)
def create_product(data:ProductInput):
    product = Product(id=next(product_ids),**data.model_dump())
    products[product.id] = product
    return product
@app.put("/products/{product_id}",response_model=Product)
def replace_product(product_id:int,data:ProductInput):
    if product_id not in products:
        raise HTTPException(status_code=404,
                            detail="Product not Found")
    product = Product(id=product_id,**data.model_dump())
    products[product_id] = product
    return product
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app,port=8003)
       