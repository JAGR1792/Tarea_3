# Generated from Aritmetica_AsocDer.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .Aritmetica_AsocDerParser import Aritmetica_AsocDerParser
else:
    from Aritmetica_AsocDerParser import Aritmetica_AsocDerParser

# This class defines a complete generic visitor for a parse tree produced by Aritmetica_AsocDerParser.

class Aritmetica_AsocDerVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by Aritmetica_AsocDerParser#inicio.
    def visitInicio(self, ctx:Aritmetica_AsocDerParser.InicioContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by Aritmetica_AsocDerParser#SumaResta.
    def visitSumaResta(self, ctx:Aritmetica_AsocDerParser.SumaRestaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by Aritmetica_AsocDerParser#MulDiv.
    def visitMulDiv(self, ctx:Aritmetica_AsocDerParser.MulDivContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by Aritmetica_AsocDerParser#Numero.
    def visitNumero(self, ctx:Aritmetica_AsocDerParser.NumeroContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by Aritmetica_AsocDerParser#Parentesis.
    def visitParentesis(self, ctx:Aritmetica_AsocDerParser.ParentesisContext):
        return self.visitChildren(ctx)



del Aritmetica_AsocDerParser