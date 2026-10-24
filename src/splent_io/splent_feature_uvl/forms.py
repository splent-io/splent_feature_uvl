from flask_wtf import FlaskForm
from wtforms import SubmitField


class SplentFeatureUvlForm(FlaskForm):
    submit = SubmitField("Save splent_feature_uvl")
