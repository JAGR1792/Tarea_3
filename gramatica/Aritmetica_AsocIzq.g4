/**
 * Gramática aritmética con asociatividad por IZQUIERDA
 * En ANTLR, la asociatividad izquierda es la predeterminada.
 * 
 * Ejemplo: 10 - 5 - 2
 * Con asoc. izquierda: (10 - 5) - 2 = 3
 * Con asoc. derecha: 10 - (5 - 2) = 7
 */

grammar Aritmetica_AsocIzq;

// Punto de entrada
inicio: expresion EOF;

// Expresión: suma y resta (nivel más bajo de precedencia)
expresion
    : multiplicacion (SUMA multiplicacion)* #SumaResta
    | multiplicacion (RESTA multiplicacion)* #SumaResta
    ;

// Multiplicación y división (nivel intermedio de precedencia)
multiplicacion
    : primaria (MUL primaria)* #MulDiv
    | primaria (DIV primaria)* #MulDiv
    ;

// Primaria: números y paréntesis (nivel más alto de precedencia)
primaria
    : NUMERO #Numero
    | LPAREN expresion RPAREN #Parentesis
    ;

// Tokens
SUMA: '+';
RESTA: '-';
MUL: '*';
DIV: '/';
LPAREN: '(';
RPAREN: ')';
NUMERO: [0-9]+;
WS: [ \t\n\r]+ -> skip;
