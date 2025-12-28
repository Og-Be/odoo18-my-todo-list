from odoo import models, fields, api
from odoo.exceptions import ValidationError


class TodoList(models.Model):
    _name = "todo.list"
    _description = "Todo List"

    name = fields.Char(required=True)
    start_date = fields.Datetime(required=True)
    end_date = fields.Datetime(required=True)

    tag_ids = fields.Many2many("todo.tag", string="Tags")
    participant_ids = fields.Many2many("res.users", string="Attendees")

    state = fields.Selection(
        [
            ("draft", "Draft"),
            ("in_progress", "In Progress"),
            ("complete", "Complete"),
        ],
        default="draft",
        required=True,
    )

    line_ids = fields.One2many(
        "todo.list.line", "todo_id", string="Items"
    )

    all_done = fields.Boolean(
        compute="_compute_all_done", store=False
    )

    # -------------------------
    # Constraints
    # -------------------------
    @api.constrains("start_date", "end_date")
    def _check_dates(self):
        for rec in self:
            if rec.end_date <= rec.start_date:
                raise ValidationError(
                    "End Date must be greater than Start Date."
                )

    @api.depends("line_ids.is_done")
    def _compute_all_done(self):
        for rec in self:
            rec.all_done = bool(rec.line_ids) and all(
                rec.line_ids.mapped("is_done")
            )

    # -------------------------
    # State actions (IMPORTANT)
    # -------------------------
    def action_start(self):
        for rec in self:
            if rec.state == "draft":
                rec.state = "in_progress"

    def action_complete(self):
        for rec in self:
            if rec.state == "in_progress" and rec.all_done:
                rec.state = "complete"

    # -------------------------
    # Lock record when complete
    # -------------------------
    def write(self, vals):
        for rec in self:
            if rec.state == "complete":
                raise ValidationError(
                    "You cannot modify a completed To-Do."
                )
        return super().write(vals)
