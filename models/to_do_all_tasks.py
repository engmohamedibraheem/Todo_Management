from odoo import models,fields

class ToDoTasks(models.Model):
    _name='todo.task'
    _description = 'To Do Task'
    _inherit = ['mail.thread','mail.activity.mixin']

    task_name=fields.Char(size=20,required=1,tracking=1)
    assign_to=fields.Many2many('res.partner',tracking=1)
    description=fields.Text(required=1,size=70,tracking=1)
    due_date=fields.Date(required=1,tracking=1)
    status=fields.Selection([('new','New'),('in_progress','In Progress'),('completed','Completed')],default='new',readonly=1,tracking=1)

    #Status Functions
    def action_in_progress(self):
        for rec in self:
            rec.write({'status':'in_progress'})
    def action_completed(self):
        for rec in self:
            rec.write({'status':'completed'})