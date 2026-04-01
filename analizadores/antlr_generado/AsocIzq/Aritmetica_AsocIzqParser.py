# Generated from Aritmetica_AsocIzq.g4 by ANTLR 4.13.2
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
        4,1,8,55,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,1,0,1,0,1,0,1,1,1,1,1,1,
        5,1,15,8,1,10,1,12,1,18,9,1,1,1,1,1,1,1,5,1,23,8,1,10,1,12,1,26,
        9,1,3,1,28,8,1,1,2,1,2,1,2,5,2,33,8,2,10,2,12,2,36,9,2,1,2,1,2,1,
        2,5,2,41,8,2,10,2,12,2,44,9,2,3,2,46,8,2,1,3,1,3,1,3,1,3,1,3,3,3,
        53,8,3,1,3,0,0,4,0,2,4,6,0,0,57,0,8,1,0,0,0,2,27,1,0,0,0,4,45,1,
        0,0,0,6,52,1,0,0,0,8,9,3,2,1,0,9,10,5,0,0,1,10,1,1,0,0,0,11,16,3,
        4,2,0,12,13,5,1,0,0,13,15,3,4,2,0,14,12,1,0,0,0,15,18,1,0,0,0,16,
        14,1,0,0,0,16,17,1,0,0,0,17,28,1,0,0,0,18,16,1,0,0,0,19,24,3,4,2,
        0,20,21,5,2,0,0,21,23,3,4,2,0,22,20,1,0,0,0,23,26,1,0,0,0,24,22,
        1,0,0,0,24,25,1,0,0,0,25,28,1,0,0,0,26,24,1,0,0,0,27,11,1,0,0,0,
        27,19,1,0,0,0,28,3,1,0,0,0,29,34,3,6,3,0,30,31,5,3,0,0,31,33,3,6,
        3,0,32,30,1,0,0,0,33,36,1,0,0,0,34,32,1,0,0,0,34,35,1,0,0,0,35,46,
        1,0,0,0,36,34,1,0,0,0,37,42,3,6,3,0,38,39,5,4,0,0,39,41,3,6,3,0,
        40,38,1,0,0,0,41,44,1,0,0,0,42,40,1,0,0,0,42,43,1,0,0,0,43,46,1,
        0,0,0,44,42,1,0,0,0,45,29,1,0,0,0,45,37,1,0,0,0,46,5,1,0,0,0,47,
        53,5,7,0,0,48,49,5,5,0,0,49,50,3,2,1,0,50,51,5,6,0,0,51,53,1,0,0,
        0,52,47,1,0,0,0,52,48,1,0,0,0,53,7,1,0,0,0,7,16,24,27,34,42,45,52
    ]

class Aritmetica_AsocIzqParser ( Parser ):

    grammarFileName = "Aritmetica_AsocIzq.g4"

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
            return self.getTypedRuleContext(Aritmetica_AsocIzqParser.ExpresionContext,0)


        def EOF(self):
            return self.getToken(Aritmetica_AsocIzqParser.EOF, 0)

        def getRuleIndex(self):
            return Aritmetica_AsocIzqParser.RULE_inicio

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInicio" ):
                return visitor.visitInicio(self)
            else:
                return visitor.visitChildren(self)




    def inicio(self):

        localctx = Aritmetica_AsocIzqParser.InicioContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_inicio)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 8
            self.expresion()
            self.state = 9
            self.match(Aritmetica_AsocIzqParser.EOF)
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
            return Aritmetica_AsocIzqParser.RULE_expresion

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class SumaRestaContext(ExpresionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a Aritmetica_AsocIzqParser.ExpresionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def multiplicacion(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(Aritmetica_AsocIzqParser.MultiplicacionContext)
            else:
                return self.getTypedRuleContext(Aritmetica_AsocIzqParser.MultiplicacionContext,i)

        def SUMA(self, i:int=None):
            if i is None:
                return self.getTokens(Aritmetica_AsocIzqParser.SUMA)
            else:
                return self.getToken(Aritmetica_AsocIzqParser.SUMA, i)
        def RESTA(self, i:int=None):
            if i is None:
                return self.getTokens(Aritmetica_AsocIzqParser.RESTA)
            else:
                return self.getToken(Aritmetica_AsocIzqParser.RESTA, i)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitSumaResta" ):
                return visitor.visitSumaResta(self)
            else:
                return visitor.visitChildren(self)



    def expresion(self):

        localctx = Aritmetica_AsocIzqParser.ExpresionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_expresion)
        self._la = 0 # Token type
        try:
            self.state = 27
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,2,self._ctx)
            if la_ == 1:
                localctx = Aritmetica_AsocIzqParser.SumaRestaContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 11
                self.multiplicacion()
                self.state = 16
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==1:
                    self.state = 12
                    self.match(Aritmetica_AsocIzqParser.SUMA)
                    self.state = 13
                    self.multiplicacion()
                    self.state = 18
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass

            elif la_ == 2:
                localctx = Aritmetica_AsocIzqParser.SumaRestaContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 19
                self.multiplicacion()
                self.state = 24
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==2:
                    self.state = 20
                    self.match(Aritmetica_AsocIzqParser.RESTA)
                    self.state = 21
                    self.multiplicacion()
                    self.state = 26
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass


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
            return Aritmetica_AsocIzqParser.RULE_multiplicacion

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class MulDivContext(MultiplicacionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a Aritmetica_AsocIzqParser.MultiplicacionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def primaria(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(Aritmetica_AsocIzqParser.PrimariaContext)
            else:
                return self.getTypedRuleContext(Aritmetica_AsocIzqParser.PrimariaContext,i)

        def MUL(self, i:int=None):
            if i is None:
                return self.getTokens(Aritmetica_AsocIzqParser.MUL)
            else:
                return self.getToken(Aritmetica_AsocIzqParser.MUL, i)
        def DIV(self, i:int=None):
            if i is None:
                return self.getTokens(Aritmetica_AsocIzqParser.DIV)
            else:
                return self.getToken(Aritmetica_AsocIzqParser.DIV, i)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMulDiv" ):
                return visitor.visitMulDiv(self)
            else:
                return visitor.visitChildren(self)



    def multiplicacion(self):

        localctx = Aritmetica_AsocIzqParser.MultiplicacionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_multiplicacion)
        self._la = 0 # Token type
        try:
            self.state = 45
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,5,self._ctx)
            if la_ == 1:
                localctx = Aritmetica_AsocIzqParser.MulDivContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 29
                self.primaria()
                self.state = 34
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==3:
                    self.state = 30
                    self.match(Aritmetica_AsocIzqParser.MUL)
                    self.state = 31
                    self.primaria()
                    self.state = 36
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass

            elif la_ == 2:
                localctx = Aritmetica_AsocIzqParser.MulDivContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 37
                self.primaria()
                self.state = 42
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==4:
                    self.state = 38
                    self.match(Aritmetica_AsocIzqParser.DIV)
                    self.state = 39
                    self.primaria()
                    self.state = 44
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)

                pass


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
            return Aritmetica_AsocIzqParser.RULE_primaria

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class NumeroContext(PrimariaContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a Aritmetica_AsocIzqParser.PrimariaContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def NUMERO(self):
            return self.getToken(Aritmetica_AsocIzqParser.NUMERO, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNumero" ):
                return visitor.visitNumero(self)
            else:
                return visitor.visitChildren(self)


    class ParentesisContext(PrimariaContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a Aritmetica_AsocIzqParser.PrimariaContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def LPAREN(self):
            return self.getToken(Aritmetica_AsocIzqParser.LPAREN, 0)
        def expresion(self):
            return self.getTypedRuleContext(Aritmetica_AsocIzqParser.ExpresionContext,0)

        def RPAREN(self):
            return self.getToken(Aritmetica_AsocIzqParser.RPAREN, 0)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParentesis" ):
                return visitor.visitParentesis(self)
            else:
                return visitor.visitChildren(self)



    def primaria(self):

        localctx = Aritmetica_AsocIzqParser.PrimariaContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_primaria)
        try:
            self.state = 52
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [7]:
                localctx = Aritmetica_AsocIzqParser.NumeroContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 47
                self.match(Aritmetica_AsocIzqParser.NUMERO)
                pass
            elif token in [5]:
                localctx = Aritmetica_AsocIzqParser.ParentesisContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 48
                self.match(Aritmetica_AsocIzqParser.LPAREN)
                self.state = 49
                self.expresion()
                self.state = 50
                self.match(Aritmetica_AsocIzqParser.RPAREN)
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





