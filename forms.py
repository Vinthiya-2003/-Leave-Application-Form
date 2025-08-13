from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, DateField, SubmitField
from wtforms.validators import DataRequired, ValidationError

class LeaveApplicationForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired()])
    department = StringField("Department", validators=[DataRequired()])
    reason = TextAreaField("Reason", validators=[DataRequired()])
    start_date = DateField("Start Date", validators=[DataRequired()], format='%Y-%m-%d')
    end_date = DateField("End Date", validators=[DataRequired()], format='%Y-%m-%d')
    submit = SubmitField("Apply Leave")

    def validate_end_date(self, field):
        if field.data < self.start_date.data:
            raise ValidationError("End date cannot be before start date.")
