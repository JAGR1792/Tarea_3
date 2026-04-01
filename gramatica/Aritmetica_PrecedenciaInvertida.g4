/**
 * Gramática aritmética con PRECEDENCIA INVERTIDA
 * Invierte el orden de precedencia respecto a las matemáticas:
 * - Suma/Resta tienen MAYOR precedencia que multiplicación/división
 * 
 * Ejemplo: 3 + 4 * 5
 * Con precedencia correcta: 3 + (4 * 5) = 23
 * Con precedencia invertida: (3 + 4) * 5 = 35
 */

grammar Aritmetica_PrecedenciaInvertida;

// Punto de entrada
inicio: expresion EOF;

// Nivel 1: Multiplicación y división (MENOR precedencia - se evalúan último)
expresion
    : termino ((MUL | DIV) termino)* #MulDiv
    ;

// Nivel 2: Suma y resta (MAYOR precedencia - se evalúan primero)
termino
    : factor ((SUMA | RESTA) factor)* #SumaResta
    ;

// Nivel 3: Factores - números y paréntesis (MÁXIMA precedencia)
factor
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
