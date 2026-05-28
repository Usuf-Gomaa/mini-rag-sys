from fastapi import FastAPI, APIRouter,Depends
import os
from helpers.config import get_settings, Settings

#to define the router 
base_router =APIRouter(
    prefix= "/api/v1",
    tags = ["api_v1"],
)

@base_router.get("/") #decorator
async def welcome(app_settings : Settings = Depends(get_settings)): #async : asynchronus يفضل عشان بعد كده في البيرفومنس 

    app_name= app_settings.APP_NAME
    app_version= app_settings.APP_VERSION
    return{
        "app_name" : app_name,
        "app_version" : app_version,
    }