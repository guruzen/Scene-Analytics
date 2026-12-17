# SPDX-FileCopyrightText: (C) 2026 Intel Corporation
# SPDX-License-Identifier: Apache-2.0

"""BT-UPGRADE-AC1–AC3: exercise concurrent migrations against disposable PostgreSQL.

Run from the repo root with PYTHONPATH=control-api and DATABASE_URL pointing
to an empty PostgreSQL database named scenescape_test_*. Never use a deployed
database. This smoke test creates synthetic data and does not drop anything.
"""

import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone

import jwt
from fastapi.testclient import TestClient
from sqlalchemy import inspect
from sqlalchemy.engine import make_url

from scenescape_api import database
from scenescape_api.app import app
from scenescape_api.bluetooth_schema import bluetooth_all_table_names


def main():
  url = make_url(os.environ["DATABASE_URL"])
  if url.get_backend_name() != "postgresql" or not (url.database or "").startswith("scenescape_test_"):
    raise SystemExit("Set DATABASE_URL to a disposable scenescape_test_* PostgreSQL database")
  engine = database.get_engine()
  if inspect(engine).get_table_names():
    raise SystemExit("Refusing to use a non-empty database")

  # Simulate a previously deployed native API without any Bluetooth tables.
  tables = [table for table in database.Base.metadata.sorted_tables
            if not table.name.startswith("native_bluetooth_")]
  database.Base.metadata.create_all(engine, tables=tables)
  vision = {"objects": [{"id": "vision-1"}]}
  now = datetime.now(timezone.utc)
  with database.sessions()() as db:
    db.add(database.Resource(kind="scene", uid="test-scene",
                             payload={"uid": "test-scene", "name": "Original scene"}))
    db.add(database.Observation(scene_id="test-scene", topic="scenescape/data/scene/test-scene",
                                 observed_at=now, payload=vision))
    db.commit()

  os.environ["API_SIGNING_KEY"] = "test-signing-key-abcdefghijklmnopqrstuvwxyz"
  os.environ["BLUETOOTH_POSITIONING_ENABLED"] = "1"
  token = jwt.encode({
      "sub": "test-admin",
      "roles": ["scenescape-admin"],
      "scenes": ["*"],
      "aud": "scenescape-api",
      "iat": int(now.timestamp()),
      "exp": int((now + timedelta(minutes=10)).timestamp()),
  }, os.environ["API_SIGNING_KEY"], algorithm="HS256")
  headers = {"Authorization": "Bearer " + token}
  client = TestClient(app)
  assert client.get("/api/v1/health").status_code == 503
  live = client.get("/api/v2/scenes/test-scene/live", headers=headers)
  assert live.status_code == 200 and live.json()["bluetooth"]["status"] == "unavailable"
  assert live.json()["objects"] == vision["objects"]
  assert client.get("/api/v2/bluetooth/anchors", headers=headers).status_code == 503
  bundle = client.get("/api/v2/scenes/test-scene/bundle", headers=headers)
  assert bundle.status_code == 200 and bundle.json()["bluetooth_status"] == "unavailable"
  print("PASS: PostgreSQL schema failure is visible without losing vision data")

  def migrate():
    subprocess.run([sys.executable, "-m", "scenescape_api.cli", "migrate"], check=True, timeout=60)

  with ThreadPoolExecutor(max_workers=2) as pool:
    first, second = pool.submit(migrate), pool.submit(migrate)
    first.result()
    second.result()
  assert set(bluetooth_all_table_names()) <= set(inspect(engine).get_table_names())
  assert client.get("/api/v1/health").status_code == 200
  assert client.get("/api/v2/bluetooth/anchors", headers=headers).status_code == 200
  assert client.get("/api/v2/scenes/test-scene/live", headers=headers).json()["objects"] == vision["objects"]
  bundle = client.get("/api/v2/scenes/test-scene/bundle", headers=headers)
  assert bundle.json()["scene"]["name"] == "Original scene"
  print("PASS: concurrent PostgreSQL migrations preserve existing scene data and create Bluetooth tables")

  migrate()
  assert client.get("/api/v1/health").status_code == 200
  print("PASS: repeat migration is idempotent")
  engine.dispose()


if __name__ == "__main__":
  main()
