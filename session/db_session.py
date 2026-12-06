from models.db_models import DBSession

def get_session():
    try:
        db = DBSession()
        yield db
    finally:
        db.close()
