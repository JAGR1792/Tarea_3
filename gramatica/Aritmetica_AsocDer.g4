/**
 * Gramática aritmética con asociatividad por DERECHA
 * Se logra invirtiendo el orden de las reglas recursivas.
 * 
 * Ejemplo: 10 - 5 - 2
 * Con asoc. izquierda: (10 - 5) - 2 = 3
 * Con asoc. derecha: 10 - (5 - 2) = 7
 */

grammar Aritmetica_AsocDer;

// Punto de entrada
inicio: expresion EOF;

// Expresión: suma y resta con recursión a la DERECHA
expresion
    : primaria SUMA expresion #SumaResta
    | primaria RESTA expresion #SumaResta
    | primaria #Base
    ;

// Primaria: números y paréntesis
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
