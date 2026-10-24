from splent_framework.db import db


class Uvl(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    def __repr__(self):
        return f"Uvl<{self.id}>"
