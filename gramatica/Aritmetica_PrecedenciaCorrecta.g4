/**
 * Gramática aritmética con PRECEDENCIA CORRECTA
 * Sigue las reglas matemáticas estándar:
 * - Multiplicación/División tienen MAYOR precedencia que suma/resta
 * - Asociatividad izquierda
 * 
 * Ejemplo: 3 + 4 * 5
 * Con precedencia correcta: 3 + (4 * 5) = 3 + 20 = 23
 * Con precedencia invertida: (3 + 4) * 5 = 7 * 5 = 35
 */

grammar Aritmetica_PrecedenciaCorrecta;

// Punto de entrada
inicio: expresion EOF;

// Nivel 1: Suma y resta (MENOR precedencia - se evalúan último)
expresion
    : termino ((SUMA | RESTA) termino)* #SumaResta
    ;

// Nivel 2: Multiplicación y división (MAYOR precedencia - se evalúan primero)
termino
    : factor ((MUL | DIV) factor)* #MulDiv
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
