from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_premium: Optional[int]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_premium: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class UserMetrics(BaseModel):
    user_id: Optional[int]=None
    date: Optional[datetime.date]=None
    weight_kg: Optional[float]=None
    activity_level: Optional[str]=None
    target_calories: Optional[int]=None
    goal_type: Optional[str]=None


class ReadUserMetrics(BaseModel):
    user_id: Optional[int]=None
    date: Optional[datetime.date]=None
    weight_kg: Optional[float]=None
    activity_level: Optional[str]=None
    target_calories: Optional[int]=None
    goal_type: Optional[str]=None
    class Config:
        from_attributes = True


class FoodItems(BaseModel):
    name: Optional[str]=None
    barcode: Optional[str]=None
    source: Optional[str]=None
    calories: Optional[float]=None
    protein_g: Optional[float]=None
    carbs_g: Optional[float]=None
    fat_g: Optional[float]=None


class ReadFoodItems(BaseModel):
    name: Optional[str]=None
    barcode: Optional[str]=None
    source: Optional[str]=None
    calories: Optional[float]=None
    protein_g: Optional[float]=None
    carbs_g: Optional[float]=None
    fat_g: Optional[float]=None
    class Config:
        from_attributes = True


class Recipes(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    instructions: Optional[str]=None
    is_custom: Optional[int]=None
    created_at: Optional[Any]=None


class ReadRecipes(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    instructions: Optional[str]=None
    is_custom: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class MealLogs(BaseModel):
    user_id: Optional[int]=None
    log_date: Optional[datetime.date]=None
    meal_type: Optional[str]=None
    total_calories: Optional[float]=None
    created_at: Optional[Any]=None


class ReadMealLogs(BaseModel):
    user_id: Optional[int]=None
    log_date: Optional[datetime.date]=None
    meal_type: Optional[str]=None
    total_calories: Optional[float]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class LogEntries(BaseModel):
    meal_log_id: int
    food_item_id: int
    serving_quantity: Optional[float]=None
    unit: Optional[str]=None


class ReadLogEntries(BaseModel):
    meal_log_id: int
    food_item_id: int
    serving_quantity: Optional[float]=None
    unit: Optional[str]=None
    class Config:
        from_attributes = True


class RecipeIngredients(BaseModel):
    recipe_id: int
    food_item_id: int
    quantity: Optional[float]=None
    unit: Optional[str]=None


class ReadRecipeIngredients(BaseModel):
    recipe_id: int
    food_item_id: int
    quantity: Optional[float]=None
    unit: Optional[str]=None
    class Config:
        from_attributes = True


class MealPlans(BaseModel):
    user_id: Optional[int]=None
    start_date: Optional[datetime.date]=None
    target_calories: Optional[int]=None
    dietary_restrictions: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None


class ReadMealPlans(BaseModel):
    user_id: Optional[int]=None
    start_date: Optional[datetime.date]=None
    target_calories: Optional[int]=None
    dietary_restrictions: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_premium: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_premium: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostFoodItems(BaseModel):
    name: Optional[str]=None
    barcode: Optional[str]=None
    source: Optional[str]=None
    calories: Optional[Any]=None
    protein_g: Optional[Any]=None
    carbs_g: Optional[Any]=None
    fat_g: Optional[Any]=None

    class Config:
        from_attributes = True



class PutFoodItemsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    barcode: Optional[str]=None
    source: Optional[str]=None
    calories: Optional[Any]=None
    protein_g: Optional[Any]=None
    carbs_g: Optional[Any]=None
    fat_g: Optional[Any]=None

    class Config:
        from_attributes = True



class PostMealPlans(BaseModel):
    user_id: Optional[int]=None
    start_date: Optional[Any]=None
    target_calories: Optional[int]=None
    dietary_restrictions: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserMetricsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    date: Optional[Any]=None
    weight_kg: Optional[Any]=None
    activity_level: Optional[str]=None
    target_calories: Optional[int]=None
    goal_type: Optional[str]=None

    class Config:
        from_attributes = True



class PostLogEntries(BaseModel):
    meal_log_id: Optional[int]=None
    food_item_id: Optional[int]=None
    serving_quantity: Optional[Any]=None
    unit: Optional[str]=None

    class Config:
        from_attributes = True



class PostRecipeIngredients(BaseModel):
    recipe_id: Optional[int]=None
    food_item_id: Optional[int]=None
    quantity: Optional[Any]=None
    unit: Optional[str]=None

    class Config:
        from_attributes = True



class PutRecipeIngredientsRecipeId(BaseModel):
    recipe_id: Optional[int]=None
    food_item_id: Optional[int]=None
    quantity: Optional[Any]=None
    unit: Optional[str]=None

    class Config:
        from_attributes = True



class PutMealPlansId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    start_date: Optional[Any]=None
    target_calories: Optional[int]=None
    dietary_restrictions: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutMealLogsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    log_date: Optional[Any]=None
    meal_type: Optional[str]=None
    total_calories: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostRecipes(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    instructions: Optional[str]=None
    is_custom: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserMetrics(BaseModel):
    user_id: Optional[int]=None
    date: Optional[Any]=None
    weight_kg: Optional[Any]=None
    activity_level: Optional[str]=None
    target_calories: Optional[int]=None
    goal_type: Optional[str]=None

    class Config:
        from_attributes = True



class PutLogEntriesMealLogId(BaseModel):
    meal_log_id: Optional[int]=None
    food_item_id: Optional[int]=None
    serving_quantity: Optional[Any]=None
    unit: Optional[str]=None

    class Config:
        from_attributes = True



class PostMealLogs(BaseModel):
    user_id: Optional[int]=None
    log_date: Optional[Any]=None
    meal_type: Optional[str]=None
    total_calories: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRecipesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    name: Optional[str]=None
    instructions: Optional[str]=None
    is_custom: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetLogEntriesMealLogIdQueryParams(BaseModel):
    """Query parameter validation for get_log_entries_meal_log_id"""
    meal_log_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserMetricsIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_metrics_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLogEntriesMealLogIdQueryParams(BaseModel):
    """Query parameter validation for delete_log_entries_meal_log_id"""
    meal_log_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteRecipeIngredientsRecipeIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipe_ingredients_recipe_id"""
    recipe_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetMealLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMealLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecipesIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserMetricsIdQueryParams(BaseModel):
    """Query parameter validation for get_user_metrics_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecipesIdQueryParams(BaseModel):
    """Query parameter validation for get_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecipeIngredientsRecipeIdQueryParams(BaseModel):
    """Query parameter validation for get_recipe_ingredients_recipe_id"""
    recipe_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
