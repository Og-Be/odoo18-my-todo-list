from odoo import models, fields

class TodoListLine(models.Model):
    _name = "todo.list.line"
    _description = "Todo List Line"
    _order = "sequence, id"

    sequence = fields.Integer(default=10)
    todo_id = fields.Many2one(
        "todo.list", required=True, ondelete="cascade"
    )

    name = fields.Char(required=True)
    description = fields.Text()

    is_done = fields.Boolean(
        string="Done",
        default=False,
    )
