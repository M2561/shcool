from odoo import models ,fields

from python.Lib.email.policy import default


class teacher(models.Model):
    _name='teacher'
    name=fields.Char(required=True,string=' teacher Name')
    subject=fields.Char()
    phone=fields.Char()
    course_ids=fields.One2many('courses','teacher_id',default=0)



