from pydantic import BaseModel,Field,field_validator
from typing import Annotated,Literal

class Housing(BaseModel):
  longitude: Annotated[
    float,
    Field(
      strict=True,
      description="Enter the longitude of the house location",
      examples=[-122.25,-121.8]
    )
  ]

  latitude: Annotated[
    float,
    Field(
      strict=True,
      description="Enter the latitude of the house location",
      examples=[39.74,37.56]
    )
  ]

  housing_median_age: Annotated[
    int,
    Field(
      ge=0,
      strict=True,
      description="How old the house is",
      examples=[1,6,43]
    )
  ]

  total_rooms: Annotated[
    int,
    Field(
      strict=True,
      ge=0,
      description="Number of rooms of that house",
      examples=[2103,6500,227]
    )
  ]

  total_bedrooms: Annotated[
    int,
    Field(
      strict=True,
      ge=0,
      description="Number of bedrooms of that house",
      examples=[270,70]
    )
  ]

  population: Annotated[
    int,
    Field(
      strict=True,
      ge=0,
      description="The total number of people living in the census block",
      examples=[1606,1730]
    )
  ]

  households: Annotated[
    int,
    Field(
      strict=True,
      ge=0,
      description="The total number of occupied housing units (homes) in that census block",
      examples=[49,9]
    )
  ]

  median_income: Annotated[
    float,
    Field(
      strict=True,
      ge=0,
      description="median household income of all households in a census block",
      examples=[4.875,1.625]
    )
  ]

  ocean_proximity: str

  @field_validator("ocean_proximity", mode="before")
  @classmethod
  def validate_ocean(cls, value: str):
      value = value.strip().upper()

      allowed = {
          "INLAND",
          "<1H OCEAN",
          "NEAR OCEAN",
          "NEAR BAY",
          "ISLAND"
      }

      if value not in allowed:
          raise ValueError(
              'ocean_proximity must be one of: '
              '"INLAND", "<1H OCEAN", "NEAR OCEAN", "NEAR BAY", "ISLAND"'
          )

      return value
    


class ResponseModel(BaseModel):
   median_house_value:float