# Generated from Aritmetica_AsocIzq.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .Aritmetica_AsocIzqParser import Aritmetica_AsocIzqParser
else:
    from Aritmetica_AsocIzqParser import Aritmetica_AsocIzqParser

# This class defines a complete generic visitor for a parse tree produced by Aritmetica_AsocIzqParser.

class Aritmetica_AsocIzqVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by Aritmetica_AsocIzqParser#inicio.
    def visitInicio(self, ctx:Aritmetica_AsocIzqParser.InicioContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by Aritmetica_AsocIzqParser#SumaResta.
    def visitSumaResta(self, ctx:Aritmetica_AsocIzqParser.SumaRestaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by Aritmetica_AsocIzqParser#MulDiv.
    def visitMulDiv(self, ctx:Aritmetica_AsocIzqParser.MulDivContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by Aritmetica_AsocIzqParser#Numero.
    def visitNumero(self, ctx:Aritmetica_AsocIzqParser.NumeroContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by Aritmetica_AsocIzqParser#Parentesis.
    def visitParentesis(self, ctx:Aritmetica_AsocIzqParser.ParentesisContext):
        return self.visitChildren(ctx)



del Aritmetica_AsocIzqParser