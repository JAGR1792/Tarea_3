# Generated from Aritmetica_PrecedenciaInvertida.g4 by ANTLR 4.13.2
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
        4,1,8,35,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,1,0,1,0,1,0,1,1,1,1,1,1,
        5,1,15,8,1,10,1,12,1,18,9,1,1,2,1,2,1,2,5,2,23,8,2,10,2,12,2,26,
        9,2,1,3,1,3,1,3,1,3,1,3,3,3,33,8,3,1,3,0,0,4,0,2,4,6,0,2,1,0,3,4,
        1,0,1,2,33,0,8,1,0,0,0,2,11,1,0,0,0,4,19,1,0,0,0,6,32,1,0,0,0,8,
        9,3,2,1,0,9,10,5,0,0,1,10,1,1,0,0,0,11,16,3,4,2,0,12,13,7,0,0,0,
        13,15,3,4,2,0,14,12,1,0,0,0,15,18,1,0,0,0,16,14,1,0,0,0,16,17,1,
        0,0,0,17,3,1,0,0,0,18,16,1,0,0,0,19,24,3,6,3,0,20,21,7,1,0,0,21,
        23,3,6,3,0,22,20,1,0,0,0,23,26,1,0,0,0,24,22,1,0,0,0,24,25,1,0,0,
        0,25,5,1,0,0,0,26,24,1,0,0,0,27,33,5,7,0,0,28,29,5,5,0,0,29,30,3,
        2,1,0,30,31,5,6,0,0,31,33,1,0,0,0,32,27,1,0,0,0,32,28,1,0,0,0,33,
        7,1,0,0,0,3,16,24,32
    ]

class Aritmetica_PrecedenciaInvertidaParser ( Parser ):

    grammarFileName = "Aritmetica_PrecedenciaInvertida.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'+'", "'-'", "'*'", "'/'", "'('", "')'" ]

    symbolicNames = [ "<INVALID>", "SUMA", "RESTA", "MUL", "DIV", "LPAREN", 
                      "RPAREN", "NUMERO", "WS" ]

    RULE_inicio = 0
    RULE_expresion = 1
    RULE_termino = 2
    RULE_factor = 3

    ruleNames =  [ "inicio", "expresion", "termino", "factor" ]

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
            return self.getTypedRuleContext(Aritmetica_PrecedenciaInvertidaParser.ExpresionContext,0)


        def EOF(self):
            return self.getToken(Aritmetica_PrecedenciaInvertidaParser.EOF, 0)

        def getRuleIndex(self):
            return Aritmetica_PrecedenciaInvertidaParser.RULE_inicio

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInicio" ):
                return visitor.visitInicio(self)
            else:
                return visitor.visitChildren(self)




    def inicio(self):

        localctx = Aritmetica_PrecedenciaInvertidaParser.InicioContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_inicio)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 8
            self.expresion()
            self.state = 9
            self.match(Aritmetica_PrecedenciaInvertidaParser.EOF)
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
            return Aritmetica_PrecedenciaInvertidaParser.RULE_expresion

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class MulDivContext(ExpresionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a Aritmetica_PrecedenciaInvertidaParser.ExpresionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def termino(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(Aritmetica_PrecedenciaInvertidaParser.TerminoContext)
            else:
                return self.getTypedRuleContext(Aritmetica_PrecedenciaInvertidaParser.TerminoContext,i)

        def MUL(self, i:int=None):
            if i is None:
                return self.getTokens(Aritmetica_PrecedenciaInvertidaParser.MUL)
            else:
                return self.getToken(Aritmetica_PrecedenciaInvertidaParser.MUL, i)
        def DIV(self, i:int=None):
            if i is None:
                return self.getTokens(Aritmetica_PrecedenciaInvertidaParser.DIV)
            else:
                return self.getToken(Aritmetica_PrecedenciaInvertidaParser.DIV, i)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMulDiv" ):
                return visitor.visitMulDiv(self)
            else:
                return visitor.visitChildren(self)



    def expresion(self):

        localctx = Aritmetica_PrecedenciaInvertidaParser.ExpresionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_expresion)
        self._la = 0 # Token type
        try:
            localctx = Aritmetica_PrecedenciaInvertidaParser.MulDivContext(self, localctx)
            self.enterOuterAlt(localctx, 1)
            self.state = 11
            self.termino()
            self.state = 16
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==3 or _la==4:
                self.state = 12
                _la = self._input.LA(1)
                if not(_la==3 or _la==4):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 13
                self.termino()
                self.state = 18
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TerminoContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return Aritmetica_PrecedenciaInvertidaParser.RULE_termino

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class SumaRestaContext(TerminoContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a Aritmetica_PrecedenciaInvertidaParser.TerminoContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def factor(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(Aritmetica_PrecedenciaInvertidaParser.FactorContext)
            else:
                return self.getTypedRuleContext(Aritmetica_PrecedenciaInvertidaParser.FactorContext,i)

        def SUMA(self, i:int=None):
            if i is None:
                return self.getTokens(Aritmetica_PrecedenciaInvertidaParser.SUMA)
            else:
                return self.getToken(Aritmetica_PrecedenciaInvertidaParser.SUMA, i)
        def RESTA(self, i:int=None):
            if i is None:
                return self.getTokens(Aritmetica_PrecedenciaInvertidaParser.RESTA)
            else:
                return self.getToken(Aritmetica_PrecedenciaInvertidaParser.RESTA, i)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSumaResta" ):
                return visitor.visitSumaResta(self)
            else:
                return visitor.visitChildren(self)



    def termino(self):

        localctx = Aritmetica_PrecedenciaInvertidaParser.TerminoContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_termino)
        self._la = 0 # Token type
        try:
            localctx = Aritmetica_PrecedenciaInvertidaParser.SumaRestaContext(self, localctx)
            self.enterOuterAlt(localctx, 1)
            self.state = 19
            self.factor()
            self.state = 24
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==1 or _la==2:
                self.state = 20
                _la = self._input.LA(1)
                if not(_la==1 or _la==2):
                    self._errHandler.recoverInline(self)
                else:
                    self._errHandler.reportMatch(self)
                    self.consume()
                self.state = 21
                self.factor()
                self.state = 26
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FactorContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return Aritmetica_PrecedenciaInvertidaParser.RULE_factor

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class NumeroContext(FactorContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a Aritmetica_PrecedenciaInvertidaParser.FactorContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def NUMERO(self):
            return self.getToken(Aritmetica_PrecedenciaInvertidaParser.NUMERO, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNumero" ):
                return visitor.visitNumero(self)
            else:
                return visitor.visitChildren(self)


    class ParentesisContext(FactorContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a Aritmetica_PrecedenciaInvertidaParser.FactorContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def LPAREN(self):
            return self.getToken(Aritmetica_PrecedenciaInvertidaParser.LPAREN, 0)
        def expresion(self):
            return self.getTypedRuleContext(Aritmetica_PrecedenciaInvertidaParser.ExpresionContext,0)

        def RPAREN(self):
            return self.getToken(Aritmetica_PrecedenciaInvertidaParser.RPAREN, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParentesis" ):
                return visitor.visitParentesis(self)
            else:
                return visitor.visitChildren(self)



    def factor(self):

        localctx = Aritmetica_PrecedenciaInvertidaParser.FactorContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_factor)
        try:
            self.state = 32
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [7]:
                localctx = Aritmetica_PrecedenciaInvertidaParser.NumeroContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 27
                self.match(Aritmetica_PrecedenciaInvertidaParser.NUMERO)
                pass
            elif token in [5]:
                localctx = Aritmetica_PrecedenciaInvertidaParser.ParentesisContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 28
                self.match(Aritmetica_PrecedenciaInvertidaParser.LPAREN)
                self.state = 29
                self.expresion()
                self.state = 30
                self.match(Aritmetica_PrecedenciaInvertidaParser.RPAREN)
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





