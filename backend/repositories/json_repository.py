"""
SprintPilot AI
repositories/json_repository.py

Purpose
-------
Local JSON implementation of the repository interface.

Each collection is stored as a JSON file inside
the backend/data directory.
"""

import json
from pathlib import Path
from uuid import uuid4
from typing import Any

from repositories.base_repository import BaseRepository


class JsonRepository(BaseRepository):
    """
    JSON-based repository implementation.
    """

    def __init__(self) -> None:
        self.data_directory = Path("data")
        self.data_directory.mkdir(exist_ok=True)

    def _collection_path(self, collection: str) -> Path:
        return self.data_directory / f"{collection}.json"

    def _load(self, collection: str) -> list[dict[str, Any]]:
        path = self._collection_path(collection)

        if not path.exists():
            return []

        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)

    def _save(
        self,
        collection: str,
        data: list[dict[str, Any]],
    ) -> None:
        path = self._collection_path(collection)

        with open(path, "w", encoding="utf-8") as file:
            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False,
            )

    def create(
        self,
        collection: str,
        data: dict[str, Any],
    ) -> dict[str, Any]:

        records = self._load(collection)

        data["id"] = str(uuid4())

        records.append(data)

        self._save(collection, records)

        return data

    def get_all(self, collection: str) -> list[dict[str, Any]]:
        return self._load(collection)

    def get_by_id(
        self,
        collection: str,
        item_id: str,
    ) -> dict[str, Any] | None:

        for item in self._load(collection):
            if item["id"] == item_id:
                return item

        return None

    def update(
        self,
        collection: str,
        item_id: str,
        data: dict[str, Any],
    ) -> dict[str, Any]:

        records = self._load(collection)

        for index, item in enumerate(records):
            if item["id"] == item_id:
                records[index].update(data)
                self._save(collection, records)
                return records[index]

        raise ValueError("Record not found")

    def delete(
        self,
        collection: str,
        item_id: str,
    ) -> bool:

        records = self._load(collection)

        new_records = [
            item
            for item in records
            if item["id"] != item_id
        ]

        self._save(collection, new_records)

        return True