"""
Analisador Léxico (Scanner) para SimpleLang
"""

import re
from enum import Enum
from typing import List, NamedTuple, Optional

class TokenType(Enum):
    """
     Keywords
    """
    INT = "INT"
    FLOAT = "FLOAT"
    STRING = "STRING"
    BOOL = "BOOL"
    MAIN = "MAIN"
    IF = "IF"
    ELSE = "ELSE"
    WHILE = "WHILE"
    TRUE = "TRUE"
    FALSE = "FALSE"
    RETURN = "RETURN"
    """
    Identificadores e Literais
    """
    IDENTIFIER = "IDENTIFIER"
    INTEGER_LITERAL = "INTEGER_LITERAL"
    FLOAT_LITERAL = "FLOAT_LITERAL"
    STRING_LITERAL = "STRING_LITERAL"
    BOOLEAN_LITERAL = "BOOLEAN_LITERAL"
    
    """
    Operadores
    """
    PLUS = "PLUS"           # +
    MINUS = "MINUS"         # -
    MULTIPLY = "MULTIPLY"   # *
    DIVIDE = "DIVIDE"       # /
    MODULO = "MODULO"       # %
    ASSIGN = "ASSIGN"       # =
    EQUAL = "EQUAL"         # ==
    NOT_EQUAL = "NOT_EQUAL" # !=
    LESS = "LESS"           # <
    GREATER = "GREATER"     # >
    LESS_EQUAL = "LESS_EQUAL"     # <=
    GREATER_EQUAL = "GREATER_EQUAL" # >=
    AND = "AND"             # &&
    OR = "OR"               # ||
    NOT = "NOT"             # !
    
    """
    Keys delimitadoras
    """
    SEMICOLON = "SEMICOLON"   # ;
    COMMA = "COMMA"           # ,
    LPAREN = "LPAREN"         # (
    RPAREN = "RPAREN"         # )
    LBRACE = "LBRACE"         # {
    RBRACE = "RBRACE"         # }
    
    """
       Outros
    """
    EOF = "EOF"
    NEWLINE = "NEWLINE"
    WHITESPACE = "WHITESPACE"
    COMMENT = "COMMENT"


class Token(NamedTuple):
    type: TokenType
    value: str
    line: int
    column: int


class LexicalError(Exception):
    def __init__(self, message: str, line: int, column: int):
        self.message = message
        self.line = line
        self.column = column
        super().__init__(f"Erro léxico na linha {line}, coluna {column}: {message}")


class Lexer:
    """
    Analisador Léxico para SimpleLang
    
    Expressões utilizadas:
    - Identificadores: [a-zA-Z_][a-zA-Z0-9_]*
    - Números inteiros: [0-9]+
    - Números decimais: [0-9]+\.[0-9]+
    - Strings: "([^"\\\\]|\\\\.)*"
    - Comentários: //.*
    """
    
    def __init__(self):
        """
        Keywords
        """
        self.keywords = {
            'int': TokenType.INT,
            'float': TokenType.FLOAT,
            'string': TokenType.STRING,
            'bool': TokenType.BOOL,
            'main': TokenType.MAIN,
            'if': TokenType.IF,
            'else': TokenType.ELSE,
            'while': TokenType.WHILE,
            'true': TokenType.TRUE,
            'false': TokenType.FALSE,
            'return': TokenType.RETURN,
        }
        """
        Operadores de dois chars
        """
        self.two_char_operators = {
            '==': TokenType.EQUAL,
            '!=': TokenType.NOT_EQUAL,
            '<=': TokenType.LESS_EQUAL,
            '>=': TokenType.GREATER_EQUAL,
            '&&': TokenType.AND,
            '||': TokenType.OR,
        }
        """
       Operadores de um char
        """
        self.single_char_operators = {
            '+': TokenType.PLUS,
            '-': TokenType.MINUS,
            '*': TokenType.MULTIPLY,
            '/': TokenType.DIVIDE,
            '%': TokenType.MODULO,
            '=': TokenType.ASSIGN,
            '<': TokenType.LESS,
            '>': TokenType.GREATER,
            '!': TokenType.NOT,
        }
        """
       Delimitadores
        """
        self.delimiters = {
            ';': TokenType.SEMICOLON,
            ',': TokenType.COMMA,
            '(': TokenType.LPAREN,
            ')': TokenType.RPAREN,
            '{': TokenType.LBRACE,
            '}': TokenType.RBRACE,
        }
        """
       Expressões Regulares(Regex):
        """
        self.identifier_pattern = re.compile(r'[a-zA-Z_][a-zA-Z0-9_]*')
        self.integer_pattern = re.compile(r'[0-9]+')
        self.float_pattern = re.compile(r'[0-9]+\.[0-9]+')
        self.string_pattern = re.compile(r'"([^"\\\\]|\\\\.)*"')
        self.comment_pattern = re.compile(r'//.*')

        """
        Lista de Tokens:
        """
    def tokenize(self, source_code: str) -> List[Token]:

        tokens = []
        lines = source_code.split('\n')
        
        for line_num, line in enumerate(lines, 1):
            column = 1
            i = 0
            
            while i < len(line):
                if line[i].isspace():
                    i += 1
                    column += 1
                    continue
                
                if i < len(line) - 1 and line[i:i+2] == '//':
                   
                    break
                
                if i < len(line) - 1:
                    two_char = line[i:i+2]
                    if two_char in self.two_char_operators:
                        tokens.append(Token(
                            self.two_char_operators[two_char],
                            two_char,
                            line_num,
                            column
                        ))
                        i += 2
                        column += 2
                        continue
                
                if line[i] == '"':
                    match = self.string_pattern.match(line, i)
                    if match:
                        string_value = match.group(0)
                        tokens.append(Token(
                            TokenType.STRING_LITERAL,
                            string_value,
                            line_num,
                            column
                        ))
                        i = match.end()
                        column += len(string_value)
                        continue
                    else:
                        raise LexicalError("String não fechada", line_num, column)
                
                if line[i].isdigit():
                    match = self.float_pattern.match(line, i)
                    if match:
                        float_value = match.group(0)
                        tokens.append(Token(
                            TokenType.FLOAT_LITERAL,
                            float_value,
                            line_num,
                            column
                        ))
                        i = match.end()
                        column += len(float_value)
                        continue
                    else:
                        match = self.integer_pattern.match(line, i)
                        if match:
                            int_value = match.group(0)
                            tokens.append(Token(
                                TokenType.INTEGER_LITERAL,
                                int_value,
                                line_num,
                                column
                            ))
                            i = match.end()
                            column += len(int_value)
                            continue
                
                if line[i].isalpha() or line[i] == '_':
                    match = self.identifier_pattern.match(line, i)
                    if match:
                        identifier = match.group(0)
                        token_type = self.keywords.get(identifier, TokenType.IDENTIFIER)
                        
                        if identifier == 'true' or identifier == 'false':
                            token_type = TokenType.BOOLEAN_LITERAL
                        
                        tokens.append(Token(
                            token_type,
                            identifier,
                            line_num,
                            column
                        ))
                        i = match.end()
                        column += len(identifier)
                        continue
                
                if line[i] in self.single_char_operators:
                    tokens.append(Token(
                        self.single_char_operators[line[i]],
                        line[i],
                        line_num,
                        column
                    ))
                    i += 1
                    column += 1
                    continue
                
                if line[i] in self.delimiters:
                    tokens.append(Token(
                        self.delimiters[line[i]],
                        line[i],
                        line_num,
                        column
                    ))
                    i += 1
                    column += 1
                    continue
                
                raise LexicalError(f"Caracter não reconhecido: '{line[i]}'", line_num, column)
        
        tokens.append(Token(TokenType.EOF, "", len(lines), len(lines[-1]) + 1 if lines else 1))
        return tokens
    
    def print_tokens(self, tokens: List[Token]):
        """
        Print da tabela de tokens
        """
        print("\n" + "="*80)
        print("TABELA DE TOKENS")
        print("="*80)
        print(f"{'Token':<20} {'Lexema':<15} {'Linha':<6} {'Coluna':<6}")
        print("-"*80)
        
        for token in tokens:
            if token.type != TokenType.EOF:  
                print(f"{token.type.value:<20} {token.value:<15} {token.line:<6} {token.column:<6}")
        
        print("="*80)


def main():
    """
    Snippet para testar o lexer
    """
    sample_code = '''
    int main() {
        int x = 10;
        float y = 3.14;
        string nome = "João";
        bool ativo = true;
        
        if (x > 5) {
            x = x + 1;
        } else {
            x = x - 1;
        }
        
        while (x < 20) {
            x = x * 2;
        }
        
        return 0;
    }
    '''
    
    lexer = Lexer()
    
    try:
        print("Código fonte:")
        print("-" * 50)
        print(sample_code)
        
        tokens = lexer.tokenize(sample_code)
        lexer.print_tokens(tokens)
        
        print(f"\nTotal de tokens gerados: {len(tokens) - 1}")  # -1 para não contar EOF
        
    except LexicalError as e:
        print(f"ERRO: {e}")


if __name__ == "__main__":
    main()