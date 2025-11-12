# -*- coding: utf-8 -*-

from odoo       import models, fields, api, exceptions, _

class empresas(models.Model):
     _name             = 'curriculos.empresas'
     _description      = u'Empresas'
     _order            = 'name'
     # _sql_constraints  = {
     #     ('name_area',
     #      'UNIQUE(name)',
     #      u'A Empresa não pode ser repetida!'
     #     )
     # }

     @api.constrains('name')
     def _check_name(self):
         for empresa in self:
             if len(self.env['curriculos.empresas'].search([('name', '=', empresa.name), ('id', '!=', empresa.id)])) != 0:
                 raise exceptions.ValidationError("Empresa não pode ser repetida!")

     name              = fields.Char(
         string=u'Empresa',
     )
