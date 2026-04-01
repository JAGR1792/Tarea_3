# Generated from Aritmetica_AsocDer.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,8,29,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,1,0,1,0,1,0,1,1,1,1,1,1,
        3,1,15,8,1,1,2,1,2,1,2,3,2,20,8,2,1,3,1,3,1,3,1,3,1,3,3,3,27,8,3,
        1,3,0,0,4,0,2,4,6,0,2,1,0,1,2,1,0,3,4,27,0,8,1,0,0,0,2,11,1,0,0,
        0,4,16,1,0,0,0,6,26,1,0,0,0,8,9,3,2,1,0,9,10,5,0,0,1,10,1,1,0,0,
        0,11,14,3,4,2,0,12,13,7,0,0,0,13,15,3,2,1,0,14,12,1,0,0,0,14,15,
        1,0,0,0,15,3,1,0,0,0,16,19,3,6,3,0,17,18,7,1,0,0,18,20,3,4,2,0,19,
        17,1,0,0,0,19,20,1,0,0,0,20,5,1,0,0,0,21,27,5,7,0,0,22,23,5,5,0,
        0,23,24,3,2,1,0,24,25,5,6,0,0,25,27,1,0,0,0,26,21,1,0,0,0,26,22,
        1,0,0,0,27,7,1,0,0,0,3,14,19,26
    ]

class Aritmetica_AsocDerParser ( Parser ):

    grammarFileName = "Aritmetica_AsocDer.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'+'", "'-'", "'*'", "'/'", "'('", "')'" ]

    symbolicNames = [ "<INVALID>", "SUMA", "RESTA", "MUL", "DIV", "LPAREN", 
                      "RPAREN", "NUMERO", "WS" ]

    RULE_inicio = 0
    RULE_expresion = 1
    RULE_multiplicacion = 2
    RULE_primaria = 3

    ruleNames =  [ "inicio", "expresion", "multiplicacion", "primaria" ]

    EOF = Token.EOF
    SUMA=1
    RESTA=2
    MUL=3
    DIV=4
    LPAREN=5
    RPAREN=6
    NUMERO=7
    WS=8

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class InicioContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expresion(self):
            return self.getTypedRuleContext(Aritmetica_AsocDerParser.ExpresionContext,0)


        def EOF(self):
            return self.getToken(Aritmetica_AsocDerParser.EOF, 0)

        def getRuleIndex(self):
            return Aritmetica_AsocDerParser.RULE_inicio

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInicio" ):
                return visitor.visitInicio(self)
            else:
                return visitor.visitChildren(self)




    def inicio(self):

        localctx = Aritmetica_AsocDerParser.InicioContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_inicio)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 8
            self.expresion()
            self.state = 9
            self.match(Aritmetica_AsocDerParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExpresionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return Aritmetica_AsocDerParser.RULE_expresion

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class SumaRestaContext(ExpresionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a Aritmetica_AsocDerParser.ExpresionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def multiplicacion(self):
            return self.getTypedRuleContext(Aritmetica_AsocDerParser.MultiplicacionContext,0)

        def expresion(self):
            return self.getTypedRuleContext(Aritmetica_AsocDerParser.ExpresionContext,0)

        def SUMA(self):
            return self.getToken(Aritmetica_AsocDerParser.SUMA, 0)
        def RESTA(self):
            return self.getToken(Aritmetica_AsocDerParser.RESTA, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSumaResta" ):
                return visitor.visitSumaResta(self)
            else:
                return visitor.visitChildren(self)



    def expresion(self):

        localctx = Aritmetica_AsocDerParser.ExpresionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_expresion)
        self._la = 0 # Token type
        try:
            localctx = Aritmetica_AsocDerParser.SumaRestaContext(self, localctx)
            self.enterOuterAlt(localctx, 1)
            self.state = 11
            self.multiplicacion()
            self.state = 14
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==1 or _la==2:
                self.state = 12
                _la = self._input.LA(1)
                if not(_la==1 or _la==2):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 13
                self.expresion()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class MultiplicacionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return Aritmetica_AsocDerParser.RULE_multiplicacion

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class MulDivContext(MultiplicacionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a Aritmetica_AsocDerParser.MultiplicacionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def primaria(self):
            return self.getTypedRuleContext(Aritmetica_AsocDerParser.PrimariaContext,0)

        def multiplicacion(self):
            return self.getTypedRuleContext(Aritmetica_AsocDerParser.MultiplicacionContext,0)

        def MUL(self):
            return self.getToken(Aritmetica_AsocDerParser.MUL, 0)
        def DIV(self):
            return self.getToken(Aritmetica_AsocDerParser.DIV, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMulDiv" ):
                return visitor.visitMulDiv(self)
            else:
                return visitor.visitChildren(self)



    def multiplicacion(self):

        localctx = Aritmetica_AsocDerParser.MultiplicacionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_multiplicacion)
        self._la = 0 # Token type
        try:
            localctx = Aritmetica_AsocDerParser.MulDivContext(self, localctx)
            self.enterOuterAlt(localctx, 1)
            self.state = 16
            self.primaria()
            self.state = 19
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==3 or _la==4:
                self.state = 17
                _la = self._input.LA(1)
                if not(_la==3 or _la==4):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 18
                self.multiplicacion()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PrimariaContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return Aritmetica_AsocDerParser.RULE_primaria

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class NumeroContext(PrimariaContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a Aritmetica_AsocDerParser.PrimariaContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def NUMERO(self):
            return self.getToken(Aritmetica_AsocDerParser.NUMERO, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNumero" ):
                return visitor.visitNumero(self)
            else:
                return visitor.visitChildren(self)


    class ParentesisContext(PrimariaContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a Aritmetica_AsocDerParser.PrimariaContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def LPAREN(self):
            return self.getToken(Aritmetica_AsocDerParser.LPAREN, 0)
        def expresion(self):
            return self.getTypedRuleContext(Aritmetica_AsocDerParser.ExpresionContext,0)

        def RPAREN(self):
            return self.getToken(Aritmetica_AsocDerParser.RPAREN, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParentesis" ):
                return visitor.visitParentesis(self)
            else:
                return visitor.visitChildren(self)



    def primaria(self):

        localctx = Aritmetica_AsocDerParser.PrimariaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_primaria)
        try:
            self.state = 26
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [7]:
                localctx = Aritmetica_AsocDerParser.NumeroContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 21
                self.match(Aritmetica_AsocDerParser.NUMERO)
                pass
            elif token in [5]:
                localctx = Aritmetica_AsocDerParser.ParentesisContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 22
                self.match(Aritmetica_AsocDerParser.LPAREN)
                self.state = 23
                self.expresion()
                self.state = 24
                self.match(Aritmetica_AsocDerParser.RPAREN)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





