from pydantic import BaseModel

class BreweryResponse(BaseModel):
    id: str
    name: str
    brewery_type: str
    city: str
    country: str
    website_url: str|None
    latitude: float|int|None
    longitude: float|int|None