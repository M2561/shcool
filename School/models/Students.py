from odoo import models ,fields,api


from odoo.exceptions import ValidationError


class students(models.Model):
    _name='students'
    name=fields.Char(required=True)
    age=fields.Integer(required=True)
    gender=fields.Selection([('male','male'),('female','female')])
    mail=fields.Char()
    state=fields.Selection([('active','active'),('inactive','absent'),
                            ('sick','sickleave'),('closed','closed')],default='active')
    course_ids = fields.Many2many('courses')
    capacity_related=fields.Integer(related='course_ids.capacity')
    active = fields.Boolean(default=True)
    @api.onchange('age')
    def check_age(self):
        for rec in self:
            if rec.age and rec.age < 25:
                raise ValidationError('Age must be greater than 25')

    @api.onchange('mail')
    def check_mail(self):
        for rec in self:
            if rec.mail and  "@" not in rec.mail:
                return{
                   'warning' :{
                        "title":"Mail address not valid",
                        "message":"Mail address must has @ and domain "
                    }
                }
    def change_to_inactive(self):
        for rec in self:
            rec.state='inactive'
    def change_to_sickleave(self):
        for rec in self:
            rec.state='sick'
    def change_to_closed(self):
        for rec in self:
            rec.state='closed'