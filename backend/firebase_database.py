import firebase_admin

from firebase_admin import credentials, firestore

from pathlib import Path
from datetime import datetime, timezone

import os
import json
import base64


# Firebase service account location
BASE_DIR = Path(__file__).resolve().parent

SERVICE_ACCOUNT = BASE_DIR / "firebase-service-account.json"


# Firebase initialization
db = None


def initialize_database():

    global db

    try:

        if not firebase_admin._apps:

            # Vercel environment variable
            firebase_credentials = os.environ.get(
                "FIREBASE_SERVICE_ACCOUNT_BASE64"
            )

            if firebase_credentials:

                decoded_credentials = base64.b64decode(
                    firebase_credentials
                ).decode("utf-8")

                service_account_info = json.loads(
                    decoded_credentials
                )

                cred = credentials.Certificate(
                    service_account_info
                )

            # Local development
            else:

                cred = credentials.Certificate(
                    str(SERVICE_ACCOUNT)
                )

            firebase_admin.initialize_app(cred)

        db = firestore.client()

        # Verify database connection
        db.collection("pdf_history").limit(1).get()

        print("Firebase Firestore connected successfully!")

    except Exception as error:

        print("Firebase connection failed:", error)

        raise


# Add PDF processing history
def add_history(operation, filename, status):

    if db is None:
        raise RuntimeError("Firebase database is not initialized.")

    record = {

        "operation": operation,

        "filename": filename,

        "status": status,

        "created_at": datetime.now(timezone.utc)

    }

    db.collection("pdf_history").add(record)

    print("PDF history saved successfully!")


# Retrieve PDF processing history
def get_history():

    if db is None:
        raise RuntimeError("Firebase database is not initialized.")

    records = db.collection("pdf_history") \
        .order_by(
            "created_at",
            direction=firestore.Query.DESCENDING
        ).stream()

    history = []

    for record in records:

        data = record.to_dict()

        created_at = data.get("created_at")

        if created_at:
            data["created_at"] = created_at.isoformat()

        data["id"] = record.id

        history.append(data)

    return history