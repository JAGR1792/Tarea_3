# Generated from Aritmetica_PrecedenciaInvertida.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .Aritmetica_PrecedenciaInvertidaParser import Aritmetica_PrecedenciaInvertidaParser
else:
    from Aritmetica_PrecedenciaInvertidaParser import Aritmetica_PrecedenciaInvertidaParser

# This class defines a complete generic visitor for a parse tree produced by Aritmetica_PrecedenciaInvertidaParser.

class Aritmetica_PrecedenciaInvertidaVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by Aritmetica_PrecedenciaInvertidaParser#inicio.
    def visitInicio(self, ctx:Aritmetica_PrecedenciaInvertidaParser.InicioContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by Aritmetica_PrecedenciaInvertidaParser#MulDiv.
    def visitMulDiv(self, ctx:Aritmetica_PrecedenciaInvertidaParser.MulDivContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by Aritmetica_PrecedenciaInvertidaParser#SumaResta.
    def visitSumaResta(self, ctx:Aritmetica_PrecedenciaInvertidaParser.SumaRestaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by Aritmetica_PrecedenciaInvertidaParser#Numero.
    def visitNumero(self, ctx:Aritmetica_PrecedenciaInvertidaParser.NumeroContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by Aritmetica_PrecedenciaInvertidaParser#Parentesis.
    def visitParentesis(self, ctx:Aritmetica_PrecedenciaInvertidaParser.ParentesisContext):
        return self.visitChildren(ctx)



del Aritmetica_PrecedenciaInvertidaParser