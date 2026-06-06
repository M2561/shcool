from odoo import models ,fields,api
from odoo.exceptions import ValidationError
class courses(models.Model):
    _name='courses'
    name=fields.Char()
    capacity=fields.Integer( required=True)
    expire_date=fields.Date()
    is_expired=fields.Boolean()
    teacher_id=fields.Many2one('teacher',required=True)

    student_ids=fields.Many2many('students')
    student_count = fields.Integer(compute="_compute_student_count" )


    def check_expire_date(self):
        print("heloo")
        coures_ids=self.search([])
        for rec in coures_ids:
            if rec.expire_date and rec.expire_date < fields.date.today():
                is_expired=True
            else:
                is_expired=False



    @api.depends('student_ids')
    def _compute_student_count(self):
        for rec in self:
            rec.student_count = len(rec.student_ids)
    @api.constrains('student_ids')
    def no_of_students(self):
        for rec in self:
            if rec.student_ids and len(rec.student_ids)>rec.capacity:
                raise ValidationError("Student count is greater than capacity")


