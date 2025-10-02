"""
Analisador Sintático (Parser) para SimpleLang
Disciplina: Autômatos e Compiladores

Gramática Livre de Contexto:

programa ::= funcao_main
funcao_main ::= tipo_int MAIN LPAREN RPAREN bloco

bloco ::= LBRACE declaracoes RBRACE
declaracoes ::= declaracao declaracoes | ε

declaracao ::= declaracao_variavel
             | comando_if
             | comando_while
             | comando_atribuicao
             | comando_return

declaracao_variavel ::= tipo IDENTIFIER ASSIGN expressao SEMICOLON

tipo ::= INT | FLOAT | STRING | BOOL

comando_if ::= IF LPAREN expressao_logica RPAREN bloco
             | IF LPAREN expressao_logica RPAREN bloco ELSE bloco

comando_while ::= WHILE LPAREN expressao_logica RPAREN bloco

comando_atribuicao ::= IDENTIFIER ASSIGN expressao SEMICOLON

comando_return ::= RETURN expressao SEMICOLON

expressao ::= termo ((PLUS | MINUS) termo)*
termo ::= fator ((MULTIPLY | DIVIDE | MODULO) fator)*
fator ::= IDENTIFIER | INTEGER_LITERAL | FLOAT_LITERAL | STRING_LITERAL | BOOLEAN_LITERAL
        | LPAREN expressao RPAREN

expressao_logica ::= expressao_relacional ((AND | OR) expressao_relacional)*
expressao_relacional ::= expressao ((EQUAL | NOT_EQUAL | LESS | GREATER | LESS_EQUAL | GREATER_EQUAL) expressao)*
                        | NOT expressao_relacional
                        | BOOLEAN_LITERAL
"""

from typing import List, Optional, Any
from lexer import Token, TokenType, Lexer


class ASTNode:
    """Classe base para nós da Árvore Sintática Abstrata"""
    pass


class Programa(ASTNode):
    def __init__(self, funcao_main):
        self.funcao_main = funcao_main


class FuncaoMain(ASTNode):
    def __init__(self, bloco):
        self.bloco = bloco


class Bloco(ASTNode):
    def __init__(self, declaracoes):
        self.declaracoes = declaracoes


class DeclaracaoVariavel(ASTNode):
    def __init__(self, tipo, identificador, expressao):
        self.tipo = tipo
        self.identificador = identificador
        self.expressao = expressao


class ComandoIf(ASTNode):
    def __init__(self, condicao, bloco_then, bloco_else=None):
        self.condicao = condicao
        self.bloco_then = bloco_then
        self.bloco_else = bloco_else


class ComandoWhile(ASTNode):
    def __init__(self, condicao, bloco):
        self.condicao = condicao
        self.bloco = bloco


class ComandoAtribuicao(ASTNode):
    def __init__(self, identificador, expressao):
        self.identificador = identificador
        self.expressao = expressao


class ComandoReturn(ASTNode):
    def __init__(self, expressao):
        self.expressao = expressao


class ExpressaoAritmetica(ASTNode):
    def __init__(self, operador, esquerda, direita):
        self.operador = operador
        self.esquerda = esquerda
        self.direita = direita


class ExpressaoLogica(ASTNode):
    def __init__(self, operador, esquerda, direita):
        self.operador = operador
        self.esquerda = esquerda
        self.direita = direita


class Literal(ASTNode):
    def __init__(self, valor, tipo):
        self.valor = valor
        self.tipo = tipo


class Identificador(ASTNode):
    def __init__(self, nome):
        self.nome = nome


class SyntaxError(Exception):
    def __init__(self, message: str, token: Token):
        self.message = message
        self.token = token
        super().__init__(f"Erro sintático na linha {token.line}, coluna {token.column}: {message}")


class Parser:
    """
    Analisador Sintático Descendente Recursivo para SimpleLang
    """
    
    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.current = 0
    
    def peek(self) -> Token:
        """Retorna o token atual sem avançar"""
        if self.current < len(self.tokens):
            return self.tokens[self.current]
        return self.tokens[-1]  # EOF
    
    def advance(self) -> Token:
        """Consome e retorna o token atual"""
        token = self.peek()
        if self.current < len(self.tokens) - 1:
            self.current += 1
        return token
    
    def match(self, *token_types: TokenType) -> bool:
        """Verifica se o token atual é de um dos tipos especificados"""
        return self.peek().type in token_types
    
    def consume(self, token_type: TokenType, message: str = "") -> Token:
        """Consome um token do tipo especificado ou gera erro"""
        if self.match(token_type):
            return self.advance()
        
        if not message:
            message = f"Esperado {token_type.value}, encontrado {self.peek().type.value}"
        
        raise SyntaxError(message, self.peek())
    
    def parse(self) -> Programa:
        """
        Ponto de entrada do parser
        programa ::= funcao_main
        """
        try:
            funcao_main = self.parse_funcao_main()
            self.consume(TokenType.EOF, "Esperado fim do arquivo")
            return Programa(funcao_main)
        except SyntaxError as e:
            print(f"ERRO DE SINTAXE: {e}")
            return None
    
    def parse_funcao_main(self) -> FuncaoMain:
        """
        funcao_main ::= INT MAIN LPAREN RPAREN bloco
        """
        self.consume(TokenType.INT, "Função main deve retornar int")
        self.consume(TokenType.MAIN, "Esperado 'main'")
        self.consume(TokenType.LPAREN, "Esperado '(' após 'main'")
        self.consume(TokenType.RPAREN, "Esperado ')' após '('")
        
        bloco = self.parse_bloco()
        return FuncaoMain(bloco)
    
    def parse_bloco(self) -> Bloco:
        """
        bloco ::= LBRACE declaracoes RBRACE
        """
        self.consume(TokenType.LBRACE, "Esperado '{'")
        declaracoes = self.parse_declaracoes()
        self.consume(TokenType.RBRACE, "Esperado '}'")
        
        return Bloco(declaracoes)
    
    def parse_declaracoes(self) -> List[ASTNode]:
        """
        declaracoes ::= declaracao declaracoes | ε
        """
        declaracoes = []
        
        while not self.match(TokenType.RBRACE, TokenType.EOF):
            declaracao = self.parse_declaracao()
            if declaracao:
                declaracoes.append(declaracao)
        
        return declaracoes
    
    def parse_declaracao(self) -> Optional[ASTNode]:
        """
        declaracao ::= declaracao_variavel
                     | comando_if
                     | comando_while
                     | comando_atribuicao
                     | comando_return
        """
        if self.match(TokenType.INT, TokenType.FLOAT, TokenType.STRING, TokenType.BOOL):
            return self.parse_declaracao_variavel()
        elif self.match(TokenType.IF):
            return self.parse_comando_if()
        elif self.match(TokenType.WHILE):
            return self.parse_comando_while()
        elif self.match(TokenType.RETURN):
            return self.parse_comando_return()
        elif self.match(TokenType.IDENTIFIER):
            return self.parse_comando_atribuicao()
        else:
            raise SyntaxError(f"Declaração inválida", self.peek())
    
    def parse_declaracao_variavel(self) -> DeclaracaoVariavel:
        """
        declaracao_variavel ::= tipo IDENTIFIER ASSIGN expressao SEMICOLON
        """
        tipo = self.advance()  # INT, FLOAT, STRING, ou BOOL
        identificador = self.consume(TokenType.IDENTIFIER, "Esperado nome da variável")
        self.consume(TokenType.ASSIGN, "Esperado '=' na declaração de variável")
        expressao = self.parse_expressao()
        self.consume(TokenType.SEMICOLON, "Esperado ';' após declaração de variável")
        
        return DeclaracaoVariavel(tipo.value, identificador.value, expressao)
    
    def parse_comando_if(self) -> ComandoIf:
        """
        comando_if ::= IF LPAREN expressao_logica RPAREN bloco
                     | IF LPAREN expressao_logica RPAREN bloco ELSE bloco
        """
        self.consume(TokenType.IF)
        self.consume(TokenType.LPAREN, "Esperado '(' após 'if'")
        condicao = self.parse_expressao_logica()
        self.consume(TokenType.RPAREN, "Esperado ')' após condição do if")
        
        bloco_then = self.parse_bloco()
        
        bloco_else = None
        if self.match(TokenType.ELSE):
            self.advance()  # consome ELSE
            bloco_else = self.parse_bloco()
        
        return ComandoIf(condicao, bloco_then, bloco_else)
    
    def parse_comando_while(self) -> ComandoWhile:
        """
        comando_while ::= WHILE LPAREN expressao_logica RPAREN bloco
        """
        self.consume(TokenType.WHILE)
        self.consume(TokenType.LPAREN, "Esperado '(' após 'while'")
        condicao = self.parse_expressao_logica()
        self.consume(TokenType.RPAREN, "Esperado ')' após condição do while")
        
        bloco = self.parse_bloco()
        
        return ComandoWhile(condicao, bloco)
    
    def parse_comando_atribuicao(self) -> ComandoAtribuicao:
        """
        comando_atribuicao ::= IDENTIFIER ASSIGN expressao SEMICOLON
        """
        identificador = self.consume(TokenType.IDENTIFIER)
        self.consume(TokenType.ASSIGN, "Esperado '=' na atribuição")
        expressao = self.parse_expressao()
        self.consume(TokenType.SEMICOLON, "Esperado ';' após atribuição")
        
        return ComandoAtribuicao(identificador.value, expressao)
    
    def parse_comando_return(self) -> ComandoReturn:
        """
        comando_return ::= RETURN expressao SEMICOLON
        """
        self.consume(TokenType.RETURN)
        expressao = self.parse_expressao()
        self.consume(TokenType.SEMICOLON, "Esperado ';' após return")
        
        return ComandoReturn(expressao)
    
    def parse_expressao(self) -> ASTNode:
        """
        expressao ::= termo ((PLUS | MINUS) termo)*
        """
        esquerda = self.parse_termo()
        
        while self.match(TokenType.PLUS, TokenType.MINUS):
            operador = self.advance()
            direita = self.parse_termo()
            esquerda = ExpressaoAritmetica(operador.value, esquerda, direita)
        
        return esquerda
    
    def parse_termo(self) -> ASTNode:
        """
        termo ::= fator ((MULTIPLY | DIVIDE | MODULO) fator)*
        """
        esquerda = self.parse_fator()
        
        while self.match(TokenType.MULTIPLY, TokenType.DIVIDE, TokenType.MODULO):
            operador = self.advance()
            direita = self.parse_fator()
            esquerda = ExpressaoAritmetica(operador.value, esquerda, direita)
        
        return esquerda
    
    def parse_fator(self) -> ASTNode:
        """
        fator ::= IDENTIFIER | INTEGER_LITERAL | FLOAT_LITERAL | STRING_LITERAL | BOOLEAN_LITERAL
                | LPAREN expressao RPAREN
        """
        if self.match(TokenType.IDENTIFIER):
            return Identificador(self.advance().value)
        
        if self.match(TokenType.INTEGER_LITERAL):
            token = self.advance()
            return Literal(int(token.value), "int")
        
        if self.match(TokenType.FLOAT_LITERAL):
            token = self.advance()
            return Literal(float(token.value), "float")
        
        if self.match(TokenType.STRING_LITERAL):
            token = self.advance()
            return Literal(token.value[1:-1], "string")  # Remove aspas
        
        if self.match(TokenType.BOOLEAN_LITERAL):
            token = self.advance()
            return Literal(token.value == "true", "bool")
        
        if self.match(TokenType.LPAREN):
            self.advance()  # consome '('
            expressao = self.parse_expressao()
            self.consume(TokenType.RPAREN, "Esperado ')' após expressão")
            return expressao
        
        raise SyntaxError("Esperado identificador, literal ou '('", self.peek())
    
    def parse_expressao_logica(self) -> ASTNode:
        """
        expressao_logica ::= expressao_relacional ((AND | OR) expressao_relacional)*
        """
        esquerda = self.parse_expressao_relacional()
        
        while self.match(TokenType.AND, TokenType.OR):
            operador = self.advance()
            direita = self.parse_expressao_relacional()
            esquerda = ExpressaoLogica(operador.value, esquerda, direita)
        
        return esquerda
    
    def parse_expressao_relacional(self) -> ASTNode:
        """
        expressao_relacional ::= expressao ((EQUAL | NOT_EQUAL | LESS | GREATER | LESS_EQUAL | GREATER_EQUAL) expressao)*
                               | NOT expressao_relacional
                               | BOOLEAN_LITERAL
        """
        if self.match(TokenType.NOT):
            operador = self.advance()
            expressao = self.parse_expressao_relacional()
            return ExpressaoLogica(operador.value, None, expressao)
        
        if self.match(TokenType.BOOLEAN_LITERAL):
            token = self.advance()
            return Literal(token.value == "true", "bool")
        
        esquerda = self.parse_expressao()
        
        if self.match(TokenType.EQUAL, TokenType.NOT_EQUAL, TokenType.LESS, 
                     TokenType.GREATER, TokenType.LESS_EQUAL, TokenType.GREATER_EQUAL):
            operador = self.advance()
            direita = self.parse_expressao()
            return ExpressaoLogica(operador.value, esquerda, direita)
        
        return esquerda


def print_ast(node: ASTNode, indent: int = 0) -> None:
    """
    Imprime a Árvore Sintática Abstrata de forma hierárquica
    """
    spaces = "  " * indent
    
    if isinstance(node, Programa):
        print(f"{spaces}Programa")
        print_ast(node.funcao_main, indent + 1)
    
    elif isinstance(node, FuncaoMain):
        print(f"{spaces}FuncaoMain")
        print_ast(node.bloco, indent + 1)
    
    elif isinstance(node, Bloco):
        print(f"{spaces}Bloco")
        for declaracao in node.declaracoes:
            print_ast(declaracao, indent + 1)
    
    elif isinstance(node, DeclaracaoVariavel):
        print(f"{spaces}DeclaracaoVariavel: {node.tipo} {node.identificador}")
        print_ast(node.expressao, indent + 1)
    
    elif isinstance(node, ComandoIf):
        print(f"{spaces}ComandoIf")
        print(f"{spaces}  Condição:")
        print_ast(node.condicao, indent + 2)
        print(f"{spaces}  BlocoThen:")
        print_ast(node.bloco_then, indent + 2)
        if node.bloco_else:
            print(f"{spaces}  BlocoElse:")
            print_ast(node.bloco_else, indent + 2)
    
    elif isinstance(node, ComandoWhile):
        print(f"{spaces}ComandoWhile")
        print(f"{spaces}  Condição:")
        print_ast(node.condicao, indent + 2)
        print(f"{spaces}  Bloco:")
        print_ast(node.bloco, indent + 2)
    
    elif isinstance(node, ComandoAtribuicao):
        print(f"{spaces}ComandoAtribuicao: {node.identificador}")
        print_ast(node.expressao, indent + 1)
    
    elif isinstance(node, ComandoReturn):
        print(f"{spaces}ComandoReturn")
        print_ast(node.expressao, indent + 1)
    
    elif isinstance(node, ExpressaoAritmetica):
        print(f"{spaces}ExpressaoAritmetica: {node.operador}")
        if node.esquerda:
            print_ast(node.esquerda, indent + 1)
        if node.direita:
            print_ast(node.direita, indent + 1)
    
    elif isinstance(node, ExpressaoLogica):
        print(f"{spaces}ExpressaoLogica: {node.operador}")
        if node.esquerda:
            print_ast(node.esquerda, indent + 1)
        if node.direita:
            print_ast(node.direita, indent + 1)
    
    elif isinstance(node, Literal):
        print(f"{spaces}Literal: {node.valor} ({node.tipo})")
    
    elif isinstance(node, Identificador):
        print(f"{spaces}Identificador: {node.nome}")


def main():
    """
    Função principal para testar o analisador sintático
    """
    # Código de exemplo em SimpleLang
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
    
    print("ANALISADOR SINTÁTICO - SimpleLang")
    print("="*50)
    
    # Análise Léxica
    lexer = Lexer()
    tokens = lexer.tokenize(sample_code)
    
    print("CÓDIGO FONTE:")
    print("-" * 30)
    print(sample_code)
    
    # Análise Sintática
    parser = Parser(tokens)
    ast = parser.parse()
    
    if ast:
        print("\nÁRVORE SINTÁTICA ABSTRATA:")
        print("-" * 30)
        print_ast(ast)
        print("\nANÁLISE SINTÁTICA CONCLUÍDA COM SUCESSO!")
    else:
        print("\nFALHA NA ANÁLISE SINTÁTICA!")


if __name__ == "__main__":
    main()