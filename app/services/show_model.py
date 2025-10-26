#!/usr/bin/env python3
from app import db
from app.models import Tutorial

class ShowModelService:
    def get_all_tutorials(self):
        return Tutorial.query.all()

    def get_tutorial_by_id(self, tutorial_id):
        return Tutorial.query.get(tutorial_id)

    def add_tutorial(self, title, description):
        new_tutorial = Tutorial(title=title, description=description)
        db.session.add(new_tutorial)
        db.session.commit()
        return new_tutorial

    def delete_tutorial(self, tutorial_id):
        tutorial = self.get_tutorial_by_id(tutorial_id)
        if tutorial:
            db.session.delete(tutorial)
            db.session.commit()
            return True
        return False