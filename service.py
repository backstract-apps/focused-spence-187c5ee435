from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_food_items(db: Session):

    query = db.query(models.FoodItems)

    food_items_all = query.all()
    food_items_all = (
        [new_data.to_dict() for new_data in food_items_all]
        if food_items_all
        else food_items_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_all": food_items_all},
    }
    return res


async def get_recipe_ingredients(db: Session):

    query = db.query(models.RecipeIngredients)

    recipe_ingredients_all = query.all()
    recipe_ingredients_all = (
        [new_data.to_dict() for new_data in recipe_ingredients_all]
        if recipe_ingredients_all
        else recipe_ingredients_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipe_ingredients_all": recipe_ingredients_all},
    }
    return res


async def get_log_entries(db: Session):

    query = db.query(models.LogEntries)

    log_entries_all = query.all()
    log_entries_all = (
        [new_data.to_dict() for new_data in log_entries_all]
        if log_entries_all
        else log_entries_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"log_entries_all": log_entries_all},
    }
    return res


async def get_log_entries_meal_log_id(db: Session, meal_log_id: int):

    query = db.query(models.LogEntries)
    query = query.filter(and_(models.LogEntries.meal_log_id == meal_log_id))

    log_entries_one = query.first()

    log_entries_one = (
        (
            log_entries_one.to_dict()
            if hasattr(log_entries_one, "to_dict")
            else vars(log_entries_one)
        )
        if log_entries_one
        else log_entries_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"log_entries_one": log_entries_one},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    is_premium: int = raw_data.is_premium
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "created_at": created_at,
            "is_premium": is_premium,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    is_premium: int = raw_data.is_premium
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "email": email,
        "created_at": created_at,
        "is_premium": is_premium,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_food_items(db: Session, raw_data: schemas.PostFoodItems):
    name: str = raw_data.name
    barcode: str = raw_data.barcode
    source: str = raw_data.source
    calories: float = raw_data.calories
    protein_g: float = raw_data.protein_g
    carbs_g: float = raw_data.carbs_g
    fat_g: float = raw_data.fat_g

    record_to_be_added = {
        "name": name,
        "fat_g": fat_g,
        "source": source,
        "barcode": barcode,
        "carbs_g": carbs_g,
        "calories": calories,
        "protein_g": protein_g,
    }
    new_food_items = models.FoodItems(**record_to_be_added)
    db.add(new_food_items)
    db.commit()
    db.refresh(new_food_items)
    food_items_inserted_record = new_food_items.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_inserted_record": food_items_inserted_record},
    }
    return res


async def put_food_items_id(db: Session, raw_data: schemas.PutFoodItemsId):
    id: int = raw_data.id
    name: str = raw_data.name
    barcode: str = raw_data.barcode
    source: str = raw_data.source
    calories: float = raw_data.calories
    protein_g: float = raw_data.protein_g
    carbs_g: float = raw_data.carbs_g
    fat_g: float = raw_data.fat_g

    query = db.query(models.FoodItems)
    query = query.filter(and_(models.FoodItems.id == id))
    food_items_edited_record = query.first()

    if food_items_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "fat_g": fat_g,
            "source": source,
            "barcode": barcode,
            "carbs_g": carbs_g,
            "calories": calories,
            "protein_g": protein_g,
        }.items():
            setattr(food_items_edited_record, key, value)

        db.commit()
        db.refresh(food_items_edited_record)

        food_items_edited_record = (
            food_items_edited_record.to_dict()
            if hasattr(food_items_edited_record, "to_dict")
            else vars(food_items_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_edited_record": food_items_edited_record},
    }
    return res


async def delete_food_items_id(db: Session, id: int):

    query = db.query(models.FoodItems)
    query = query.filter(and_(models.FoodItems.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        food_items_deleted = record_to_delete.to_dict()
    else:
        food_items_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_deleted": food_items_deleted},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_meal_plans_id(db: Session, id: int):

    query = db.query(models.MealPlans)
    query = query.filter(and_(models.MealPlans.id == id))

    meal_plans_one = query.first()

    meal_plans_one = (
        (
            meal_plans_one.to_dict()
            if hasattr(meal_plans_one, "to_dict")
            else vars(meal_plans_one)
        )
        if meal_plans_one
        else meal_plans_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_one": meal_plans_one},
    }
    return res


async def post_meal_plans(db: Session, raw_data: schemas.PostMealPlans):
    user_id: int = raw_data.user_id
    start_date: datetime.date = convert_to_datetime(raw_data.start_date)
    target_calories: int = raw_data.target_calories
    dietary_restrictions: str = raw_data.dietary_restrictions
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "user_id": user_id,
        "is_active": is_active,
        "created_at": created_at,
        "start_date": start_date,
        "target_calories": target_calories,
        "dietary_restrictions": dietary_restrictions,
    }
    new_meal_plans = models.MealPlans(**record_to_be_added)
    db.add(new_meal_plans)
    db.commit()
    db.refresh(new_meal_plans)
    meal_plans_inserted_record = new_meal_plans.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_inserted_record": meal_plans_inserted_record},
    }
    return res


async def get_user_metrics(db: Session):

    query = db.query(models.UserMetrics)

    user_metrics_all = query.all()
    user_metrics_all = (
        [new_data.to_dict() for new_data in user_metrics_all]
        if user_metrics_all
        else user_metrics_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_metrics_all": user_metrics_all},
    }
    return res


async def put_user_metrics_id(db: Session, raw_data: schemas.PutUserMetricsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    date: datetime.date = convert_to_datetime(raw_data.date)
    weight_kg: float = raw_data.weight_kg
    activity_level: str = raw_data.activity_level
    target_calories: int = raw_data.target_calories
    goal_type: str = raw_data.goal_type

    query = db.query(models.UserMetrics)
    query = query.filter(and_(models.UserMetrics.id == id))
    user_metrics_edited_record = query.first()

    if user_metrics_edited_record:
        for key, value in {
            "id": id,
            "date": date,
            "user_id": user_id,
            "goal_type": goal_type,
            "weight_kg": weight_kg,
            "activity_level": activity_level,
            "target_calories": target_calories,
        }.items():
            setattr(user_metrics_edited_record, key, value)

        db.commit()
        db.refresh(user_metrics_edited_record)

        user_metrics_edited_record = (
            user_metrics_edited_record.to_dict()
            if hasattr(user_metrics_edited_record, "to_dict")
            else vars(user_metrics_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_metrics_edited_record": user_metrics_edited_record},
    }
    return res


async def delete_user_metrics_id(db: Session, id: int):

    query = db.query(models.UserMetrics)
    query = query.filter(and_(models.UserMetrics.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_metrics_deleted = record_to_delete.to_dict()
    else:
        user_metrics_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_metrics_deleted": user_metrics_deleted},
    }
    return res


async def post_log_entries(db: Session, raw_data: schemas.PostLogEntries):
    meal_log_id: int = raw_data.meal_log_id
    food_item_id: int = raw_data.food_item_id
    serving_quantity: float = raw_data.serving_quantity
    unit: str = raw_data.unit

    record_to_be_added = {
        "unit": unit,
        "meal_log_id": meal_log_id,
        "food_item_id": food_item_id,
        "serving_quantity": serving_quantity,
    }
    new_log_entries = models.LogEntries(**record_to_be_added)
    db.add(new_log_entries)
    db.commit()
    db.refresh(new_log_entries)
    log_entries_inserted_record = new_log_entries.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"log_entries_inserted_record": log_entries_inserted_record},
    }
    return res


async def delete_log_entries_meal_log_id(db: Session, meal_log_id: int):

    query = db.query(models.LogEntries)
    query = query.filter(and_(models.LogEntries.meal_log_id == meal_log_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        log_entries_deleted = record_to_delete.to_dict()
    else:
        log_entries_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"log_entries_deleted": log_entries_deleted},
    }
    return res


async def post_recipe_ingredients(db: Session, raw_data: schemas.PostRecipeIngredients):
    recipe_id: int = raw_data.recipe_id
    food_item_id: int = raw_data.food_item_id
    quantity: float = raw_data.quantity
    unit: str = raw_data.unit

    record_to_be_added = {
        "unit": unit,
        "quantity": quantity,
        "recipe_id": recipe_id,
        "food_item_id": food_item_id,
    }
    new_recipe_ingredients = models.RecipeIngredients(**record_to_be_added)
    db.add(new_recipe_ingredients)
    db.commit()
    db.refresh(new_recipe_ingredients)
    recipe_ingredients_inserted_record = new_recipe_ingredients.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "recipe_ingredients_inserted_record": recipe_ingredients_inserted_record
        },
    }
    return res


async def put_recipe_ingredients_recipe_id(
    db: Session, raw_data: schemas.PutRecipeIngredientsRecipeId
):
    recipe_id: int = raw_data.recipe_id
    food_item_id: int = raw_data.food_item_id
    quantity: float = raw_data.quantity
    unit: str = raw_data.unit

    query = db.query(models.RecipeIngredients)
    query = query.filter(and_(models.RecipeIngredients.recipe_id == recipe_id))
    recipe_ingredients_edited_record = query.first()

    if recipe_ingredients_edited_record:
        for key, value in {
            "unit": unit,
            "quantity": quantity,
            "recipe_id": recipe_id,
            "food_item_id": food_item_id,
        }.items():
            setattr(recipe_ingredients_edited_record, key, value)

        db.commit()
        db.refresh(recipe_ingredients_edited_record)

        recipe_ingredients_edited_record = (
            recipe_ingredients_edited_record.to_dict()
            if hasattr(recipe_ingredients_edited_record, "to_dict")
            else vars(recipe_ingredients_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipe_ingredients_edited_record": recipe_ingredients_edited_record},
    }
    return res


async def delete_recipe_ingredients_recipe_id(db: Session, recipe_id: int):

    query = db.query(models.RecipeIngredients)
    query = query.filter(and_(models.RecipeIngredients.recipe_id == recipe_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        recipe_ingredients_deleted = record_to_delete.to_dict()
    else:
        recipe_ingredients_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipe_ingredients_deleted": recipe_ingredients_deleted},
    }
    return res


async def put_meal_plans_id(db: Session, raw_data: schemas.PutMealPlansId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    start_date: datetime.date = convert_to_datetime(raw_data.start_date)
    target_calories: int = raw_data.target_calories
    dietary_restrictions: str = raw_data.dietary_restrictions
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.MealPlans)
    query = query.filter(and_(models.MealPlans.id == id))
    meal_plans_edited_record = query.first()

    if meal_plans_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "is_active": is_active,
            "created_at": created_at,
            "start_date": start_date,
            "target_calories": target_calories,
            "dietary_restrictions": dietary_restrictions,
        }.items():
            setattr(meal_plans_edited_record, key, value)

        db.commit()
        db.refresh(meal_plans_edited_record)

        meal_plans_edited_record = (
            meal_plans_edited_record.to_dict()
            if hasattr(meal_plans_edited_record, "to_dict")
            else vars(meal_plans_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_edited_record": meal_plans_edited_record},
    }
    return res


async def get_meal_logs(db: Session):

    query = db.query(models.MealLogs)

    meal_logs_all = query.all()
    meal_logs_all = (
        [new_data.to_dict() for new_data in meal_logs_all]
        if meal_logs_all
        else meal_logs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_logs_all": meal_logs_all},
    }
    return res


async def get_meal_logs_id(db: Session, id: int):

    query = db.query(models.MealLogs)
    query = query.filter(and_(models.MealLogs.id == id))

    meal_logs_one = query.first()

    meal_logs_one = (
        (
            meal_logs_one.to_dict()
            if hasattr(meal_logs_one, "to_dict")
            else vars(meal_logs_one)
        )
        if meal_logs_one
        else meal_logs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_logs_one": meal_logs_one},
    }
    return res


async def put_meal_logs_id(db: Session, raw_data: schemas.PutMealLogsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    log_date: datetime.date = convert_to_datetime(raw_data.log_date)
    meal_type: str = raw_data.meal_type
    total_calories: float = raw_data.total_calories
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.MealLogs)
    query = query.filter(and_(models.MealLogs.id == id))
    meal_logs_edited_record = query.first()

    if meal_logs_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "log_date": log_date,
            "meal_type": meal_type,
            "created_at": created_at,
            "total_calories": total_calories,
        }.items():
            setattr(meal_logs_edited_record, key, value)

        db.commit()
        db.refresh(meal_logs_edited_record)

        meal_logs_edited_record = (
            meal_logs_edited_record.to_dict()
            if hasattr(meal_logs_edited_record, "to_dict")
            else vars(meal_logs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_logs_edited_record": meal_logs_edited_record},
    }
    return res


async def delete_meal_logs_id(db: Session, id: int):

    query = db.query(models.MealLogs)
    query = query.filter(and_(models.MealLogs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        meal_logs_deleted = record_to_delete.to_dict()
    else:
        meal_logs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_logs_deleted": meal_logs_deleted},
    }
    return res


async def get_meal_plans(db: Session):

    query = db.query(models.MealPlans)

    meal_plans_all = query.all()
    meal_plans_all = (
        [new_data.to_dict() for new_data in meal_plans_all]
        if meal_plans_all
        else meal_plans_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_all": meal_plans_all},
    }
    return res


async def post_recipes(db: Session, raw_data: schemas.PostRecipes):
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    instructions: str = raw_data.instructions
    is_custom: int = raw_data.is_custom
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "user_id": user_id,
        "is_custom": is_custom,
        "created_at": created_at,
        "instructions": instructions,
    }
    new_recipes = models.Recipes(**record_to_be_added)
    db.add(new_recipes)
    db.commit()
    db.refresh(new_recipes)
    recipes_inserted_record = new_recipes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_inserted_record": recipes_inserted_record},
    }
    return res


async def delete_recipes_id(db: Session, id: int):

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        recipes_deleted = record_to_delete.to_dict()
    else:
        recipes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_deleted": recipes_deleted},
    }
    return res


async def get_food_items_id(db: Session, id: int):

    query = db.query(models.FoodItems)
    query = query.filter(and_(models.FoodItems.id == id))

    food_items_one = query.first()

    food_items_one = (
        (
            food_items_one.to_dict()
            if hasattr(food_items_one, "to_dict")
            else vars(food_items_one)
        )
        if food_items_one
        else food_items_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"food_items_one": food_items_one},
    }
    return res


async def get_user_metrics_id(db: Session, id: int):

    query = db.query(models.UserMetrics)
    query = query.filter(and_(models.UserMetrics.id == id))

    user_metrics_one = query.first()

    user_metrics_one = (
        (
            user_metrics_one.to_dict()
            if hasattr(user_metrics_one, "to_dict")
            else vars(user_metrics_one)
        )
        if user_metrics_one
        else user_metrics_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_metrics_one": user_metrics_one},
    }
    return res


async def get_recipes(db: Session):

    query = db.query(models.Recipes)

    recipes_all = query.all()
    recipes_all = (
        [new_data.to_dict() for new_data in recipes_all] if recipes_all else recipes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_all": recipes_all},
    }
    return res


async def post_user_metrics(db: Session, raw_data: schemas.PostUserMetrics):
    user_id: int = raw_data.user_id
    date: datetime.date = convert_to_datetime(raw_data.date)
    weight_kg: float = raw_data.weight_kg
    activity_level: str = raw_data.activity_level
    target_calories: int = raw_data.target_calories
    goal_type: str = raw_data.goal_type

    record_to_be_added = {
        "date": date,
        "user_id": user_id,
        "goal_type": goal_type,
        "weight_kg": weight_kg,
        "activity_level": activity_level,
        "target_calories": target_calories,
    }
    new_user_metrics = models.UserMetrics(**record_to_be_added)
    db.add(new_user_metrics)
    db.commit()
    db.refresh(new_user_metrics)
    user_metrics_inserted_record = new_user_metrics.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_metrics_inserted_record": user_metrics_inserted_record},
    }
    return res


async def get_recipes_id(db: Session, id: int):

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))

    recipes_one = query.first()

    recipes_one = (
        (
            recipes_one.to_dict()
            if hasattr(recipes_one, "to_dict")
            else vars(recipes_one)
        )
        if recipes_one
        else recipes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_one": recipes_one},
    }
    return res


async def get_recipe_ingredients_recipe_id(db: Session, recipe_id: int):

    query = db.query(models.RecipeIngredients)
    query = query.filter(and_(models.RecipeIngredients.recipe_id == recipe_id))

    recipe_ingredients_one = query.first()

    recipe_ingredients_one = (
        (
            recipe_ingredients_one.to_dict()
            if hasattr(recipe_ingredients_one, "to_dict")
            else vars(recipe_ingredients_one)
        )
        if recipe_ingredients_one
        else recipe_ingredients_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipe_ingredients_one": recipe_ingredients_one},
    }
    return res


async def put_log_entries_meal_log_id(
    db: Session, raw_data: schemas.PutLogEntriesMealLogId
):
    meal_log_id: int = raw_data.meal_log_id
    food_item_id: int = raw_data.food_item_id
    serving_quantity: float = raw_data.serving_quantity
    unit: str = raw_data.unit

    query = db.query(models.LogEntries)
    query = query.filter(and_(models.LogEntries.meal_log_id == meal_log_id))
    log_entries_edited_record = query.first()

    if log_entries_edited_record:
        for key, value in {
            "unit": unit,
            "meal_log_id": meal_log_id,
            "food_item_id": food_item_id,
            "serving_quantity": serving_quantity,
        }.items():
            setattr(log_entries_edited_record, key, value)

        db.commit()
        db.refresh(log_entries_edited_record)

        log_entries_edited_record = (
            log_entries_edited_record.to_dict()
            if hasattr(log_entries_edited_record, "to_dict")
            else vars(log_entries_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"log_entries_edited_record": log_entries_edited_record},
    }
    return res


async def post_meal_logs(db: Session, raw_data: schemas.PostMealLogs):
    user_id: int = raw_data.user_id
    log_date: datetime.date = convert_to_datetime(raw_data.log_date)
    meal_type: str = raw_data.meal_type
    total_calories: float = raw_data.total_calories
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "user_id": user_id,
        "log_date": log_date,
        "meal_type": meal_type,
        "created_at": created_at,
        "total_calories": total_calories,
    }
    new_meal_logs = models.MealLogs(**record_to_be_added)
    db.add(new_meal_logs)
    db.commit()
    db.refresh(new_meal_logs)
    meal_logs_inserted_record = new_meal_logs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_logs_inserted_record": meal_logs_inserted_record},
    }
    return res


async def put_recipes_id(db: Session, raw_data: schemas.PutRecipesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    name: str = raw_data.name
    instructions: str = raw_data.instructions
    is_custom: int = raw_data.is_custom
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Recipes)
    query = query.filter(and_(models.Recipes.id == id))
    recipes_edited_record = query.first()

    if recipes_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "user_id": user_id,
            "is_custom": is_custom,
            "created_at": created_at,
            "instructions": instructions,
        }.items():
            setattr(recipes_edited_record, key, value)

        db.commit()
        db.refresh(recipes_edited_record)

        recipes_edited_record = (
            recipes_edited_record.to_dict()
            if hasattr(recipes_edited_record, "to_dict")
            else vars(recipes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"recipes_edited_record": recipes_edited_record},
    }
    return res


async def delete_meal_plans_id(db: Session, id: int):

    query = db.query(models.MealPlans)
    query = query.filter(and_(models.MealPlans.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        meal_plans_deleted = record_to_delete.to_dict()
    else:
        meal_plans_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"meal_plans_deleted": meal_plans_deleted},
    }
    return res
