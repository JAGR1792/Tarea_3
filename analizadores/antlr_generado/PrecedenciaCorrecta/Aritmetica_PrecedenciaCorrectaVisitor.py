# Generated from Aritmetica_PrecedenciaCorrecta.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .Aritmetica_PrecedenciaCorrectaParser import Aritmetica_PrecedenciaCorrectaParser
else:
    from Aritmetica_PrecedenciaCorrectaParser import Aritmetica_PrecedenciaCorrectaParser

# This class defines a complete generic visitor for a parse tree produced by Aritmetica_PrecedenciaCorrectaParser.

class Aritmetica_PrecedenciaCorrectaVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by Aritmetica_PrecedenciaCorrectaParser#inicio.
    def visitInicio(self, ctx:Aritmetica_PrecedenciaCorrectaParser.InicioContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by Aritmetica_PrecedenciaCorrectaParser#SumaResta.
    def visitSumaResta(self, ctx:Aritmetica_PrecedenciaCorrectaParser.SumaRestaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by Aritmetica_PrecedenciaCorrectaParser#MulDiv.
    def visitMulDiv(self, ctx:Aritmetica_PrecedenciaCorrectaParser.MulDivContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by Aritmetica_PrecedenciaCorrectaParser#Numero.
    def visitNumero(self, ctx:Aritmetica_PrecedenciaCorrectaParser.NumeroContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by Aritmetica_PrecedenciaCorrectaParser#Parentesis.
    def visitParentesis(self, ctx:Aritmetica_PrecedenciaCorrectaParser.ParentesisContext):
        return self.visitChildren(ctx)



del Aritmetica_PrecedenciaCorrectaParser