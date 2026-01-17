# app/models/travel_state.py
from pydantic import BaseModel
from typing import Optional, List

class TravelState(BaseModel):
    greeting_done: bool = False

    start_city: Optional[str] = None
    start_location: Optional[str] = None

    destination_city: Optional[str] = None
    destination_location: Optional[str] = None

    start_datetime: Optional[str] = None
    number_of_days: Optional[int] = None

    travel_mode: Optional[str] = None
    start_drop_required: Optional[bool] = None
    start_drop_mode: Optional[str] = None

    stay_mode: Optional[str] = None
    food_preferences: Optional[List[str]] = None

    local_transport_mode: Optional[str] = None

    destination_drop_required: Optional[bool] = None
    destination_drop_mode: Optional[str] = None

    estimated_budget: Optional[int] = None
